import { ButtonLink, EmptyState, Page, PageHeader } from '../components/ui';

export default function NotFoundPage() {
  return (
    <Page width="narrow">
      <PageHeader eyebrow="404" title="Page not found" />
      <EmptyState
        title="Nothing lives at this address."
        action={<ButtonLink to="/">Back to Today</ButtonLink>}
      />
    </Page>
  );
}
