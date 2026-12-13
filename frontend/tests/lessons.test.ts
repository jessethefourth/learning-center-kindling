import { describe, expect, it } from 'vitest';
import { partFromSearch, partHref } from '../src/lib/lessons';

describe('partFromSearch', () => {
  it.each([
    [null, 1],
    ['2', 2],
    ['0', 1],
    ['-3', 1],
    ['abc', 1],
    ['999', 50],
  ])('%s -> %i', (raw, want) => {
    expect(partFromSearch(raw)).toBe(want);
  });
});

describe('partHref', () => {
  it('leaves part 1 and single lessons as the plain topic address', () => {
    expect(partHref('net.subnetting', 1)).toBe('/topics/net.subnetting');
    expect(partHref('net.subnetting', null)).toBe('/topics/net.subnetting');
  });
  it('adds ?part for later parts and encodes the id', () => {
    expect(partHref('net.subnetting', 3)).toBe('/topics/net.subnetting?part=3');
    expect(partHref('a/b', 2)).toBe('/topics/a%2Fb?part=2');
  });
});
