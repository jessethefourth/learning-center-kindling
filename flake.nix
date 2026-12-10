{
  description = "Kindling: private learning center (dev environment)";

  # The exact nixpkgs revision is pinned in flake.lock, so everyone gets identical tools.
  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";

  outputs = { self, nixpkgs }:
    let
      systems = [ "x86_64-linux" "aarch64-linux" ];
      forAllSystems = f: nixpkgs.lib.genAttrs systems (system: f nixpkgs.legacyPackages.${system});
    in
    {
      devShells = forAllSystems (pkgs:
        let
          python = pkgs.python312;
        in
        {
          default = pkgs.mkShell {
            packages = [
              python
              pkgs.uv # Python package manager (reads backend/uv.lock)
              pkgs.nodejs_22 # Node.js LTS + npm (reads frontend/package-lock.json)
              pkgs.sqlite
              pkgs.git
              pkgs.gnumake
            ];

            # Make uv use Nix's Python instead of downloading its own.
            UV_PYTHON_DOWNLOADS = "never";
            UV_PYTHON = "${python}/bin/python3";

            # Some Python packages ship pre-compiled code (e.g. pydantic-core) that needs the C++
            # runtime library. NixOS keeps it out of the default search path, so add it here,
            # inside this shell only, instead of changing the whole system.
            LD_LIBRARY_PATH = pkgs.lib.makeLibraryPath [ pkgs.stdenv.cc.cc.lib ];

            shellHook = ''
              echo "Kindling dev shell: python $(python3 --version | cut -d' ' -f2), node $(node --version), uv $(uv --version | cut -d' ' -f2)"
            '';
          };
        });
    };
}
