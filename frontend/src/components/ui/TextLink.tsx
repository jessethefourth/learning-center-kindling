import { Link, type LinkProps } from 'react-router';

/**
 * A link that stands on its own line (a list title, "Back to the graph"): padded to 44px tall.
 * Links inside a sentence are plain <Link>/<a> and need no padding.
 */
export function TextLink({ className = '', ...rest }: LinkProps) {
  return (
    <Link
      className={`text-accent-text inline-flex min-h-11 items-center underline-offset-4 hover:underline ${className}`}
      {...rest}
    />
  );
}
