import cytoscape, { type Core, type ElementDefinition } from 'cytoscape';
import { useEffect, useRef } from 'react';

export type GraphLayout = 'cose' | 'breadthfirst';

type Props = {
  elements: ElementDefinition[];
  layout: GraphLayout;
  onSelect: (topicId: string) => void;
};

const STYLE: cytoscape.StylesheetJson = [
  {
    selector: 'node',
    style: {
      'background-color': 'data(color)',
      'border-color': 'data(color)',
      label: 'data(label)',
      width: 'data(size)',
      height: 'data(size)',
      'font-size': 9,
      color: '#a3a3a3',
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
    style: { 'outline-width': 2, 'outline-color': '#facc15', 'outline-offset': 2 },
  },
  {
    selector: 'node:selected',
    style: { 'border-width': 4, 'border-color': '#f97316' },
  },
  {
    selector: 'edge.prereq',
    style: {
      width: 1.2,
      'line-color': '#a3a3a3',
      'target-arrow-color': '#a3a3a3',
      'target-arrow-shape': 'triangle',
      'curve-style': 'bezier',
      'arrow-scale': 0.7,
    },
  },
  {
    selector: 'edge.bridge',
    style: {
      width: 2,
      'line-color': '#facc15',
      'line-style': 'dashed',
      'curve-style': 'bezier',
      opacity: 0.8,
    },
  },
];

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
      style: STYLE,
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
