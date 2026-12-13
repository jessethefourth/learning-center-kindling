import cytoscape, { type Core, type ElementDefinition } from 'cytoscape';
import { useEffect, useRef } from 'react';
import { cssVar } from '../lib/tokens';

export type GraphLayout = 'cose' | 'breadthfirst';

type Props = {
  elements: ElementDefinition[];
  layout: GraphLayout;
  onSelect: (topicId: string) => void;
};

/**
 * Cytoscape draws on a <canvas>, so it can't use CSS classes: the theme colors are read from the
 * design tokens when the graph is built (lib/tokens.ts). Field colors come with each node.
 */
function graphStyle(): cytoscape.StylesheetJson {
  const muted = cssVar('--text-muted', 'gray');
  const bridge = cssVar('--bridge', 'violet');
  const accent = cssVar('--accent', 'green');
  const font = cssVar('--typeface-mono', 'monospace');
  return [
    {
      selector: 'node',
      style: {
        'background-color': 'data(color)',
        'border-color': 'data(color)',
        label: 'data(label)',
        width: 'data(size)',
        height: 'data(size)',
        'font-size': 9,
        color: muted,
        'font-family': font,
        'text-valign': 'bottom',
        'text-margin-y': 3,
        'text-wrap': 'wrap',
        'text-max-width': '90px',
      },
    },
    // Mastery: how filled-in a dot is shows how far along you are (legend on the graph page).
    {
      selector: 'node.mastery-unknown',
      style: {
        'background-opacity': 0.12,
        'border-width': 1,
        'border-style': 'dashed',
        'border-opacity': 0.7,
      },
    },
    {
      selector: 'node.mastery-learning',
      style: { 'background-opacity': 0.12, 'border-width': 3 },
    },
    {
      // A "pie" slice covering half the dot = half filled.
      selector: 'node.mastery-practiced',
      style: {
        'background-opacity': 0.12,
        'border-width': 2,
        'pie-size': '100%',
        'pie-1-background-color': 'data(color)',
        'pie-1-background-size': 50,
      },
    },
    {
      selector: 'node.mastery-mastered, node.mastery-tested_out',
      style: { 'background-opacity': 1, 'border-width': 0 },
    },
    {
      // Bridges use the outline (outside the border), so they don't hide the mastery ring.
      selector: 'node.bridge-topic',
      style: { 'outline-width': 2, 'outline-color': bridge, 'outline-offset': 2 },
    },
    {
      selector: 'node:selected',
      style: { 'border-width': 4, 'border-color': accent },
    },
    {
      selector: 'edge.prereq',
      style: {
        width: 1.2,
        'line-color': muted,
        'target-arrow-color': muted,
        'target-arrow-shape': 'triangle',
        'curve-style': 'bezier',
        'arrow-scale': 0.7,
      },
    },
    {
      selector: 'edge.bridge',
      style: {
        width: 2,
        'line-color': bridge,
        'line-style': 'dashed',
        'curve-style': 'bezier',
        opacity: 0.8,
      },
    },
  ];
}

/** The interactive topic map. Cytoscape draws on a <canvas>; React only owns the container. */
export default function TopicGraph({ elements, layout, onSelect }: Props) {
  const containerRef = useRef<HTMLDivElement>(null);
  const onSelectRef = useRef(onSelect);

  useEffect(() => {
    onSelectRef.current = onSelect;
  }, [onSelect]);

  useEffect(() => {
    if (!containerRef.current) return;
    const cy: Core = cytoscape({
      container: containerRef.current,
      elements,
      style: graphStyle(),
      layout:
        layout === 'cose'
          ? { name: 'cose', animate: false, nodeRepulsion: () => 9000, idealEdgeLength: () => 60 }
          : { name: 'breadthfirst', directed: true, spacingFactor: 0.9 },
      minZoom: 0.15,
      maxZoom: 3,
    });
    cy.on('tap', 'node', (event) => onSelectRef.current(event.target.id()));
    return () => cy.destroy();
  }, [elements, layout]);

  return (
    <div
      ref={containerRef}
      className="relative h-full w-full"
      role="img"
      aria-label="Map of topics and how they connect"
    />
  );
}
