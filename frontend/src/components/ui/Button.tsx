import type { ButtonHTMLAttributes } from 'react';
import { Link, type LinkProps } from 'react-router';

export type ButtonVariant = 'primary' | 'secondary' | 'bridge';

const BASE =
  'inline-flex min-h-12 shrink-0 items-center justify-center gap-2 rounded-button ' +
  'font-bold whitespace-nowrap no-underline transition-[background-color,color,transform] ' +
  'active:scale-[0.98] disabled:cursor-not-allowed disabled:opacity-50 disabled:active:scale-100';

const VARIANTS: Record<ButtonVariant, string> = {
  // filled: the one main action in a view
  primary: 'bg-accent text-on-accent hover:bg-accent-text',
  // outlined: everything else
  secondary: 'border-2 border-accent text-accent-text hover:bg-surface-raised',
  // outlined in the bridge color: bridges only
  bridge: 'border-2 border-bridge text-bridge-text hover:bg-surface-raised',
};

/** The class list for a button, for the rare element that can't be <Button> or <ButtonLink>. */
export function buttonClass(variant: ButtonVariant = 'secondary', square = false): string {
  // Square buttons get a fixed width and no side padding. (Both padding classes on one element
  // would let whichever Tailwind writes last win, so square buttons came out uneven.)
  return `${BASE} ${VARIANTS[variant]} ${square ? 'w-12 px-0' : 'px-[22px]'}`;
}

type Common = { variant?: ButtonVariant; square?: boolean };

/** A rectangular button, 48px tall. Labels never wrap. `square` is for one-icon buttons. */
export function Button({
  variant = 'secondary',
  square,
  className = '',
  type = 'button',
  ...rest
}: ButtonHTMLAttributes<HTMLButtonElement> & Common) {
  return (
    <button type={type} className={`${buttonClass(variant, square)} ${className}`} {...rest} />
  );
}

/** A link that looks like a button: for actions that go to another page. */
export function ButtonLink({
  variant = 'secondary',
  square,
  className = '',
  ...rest
}: LinkProps & Common) {
  return <Link className={`${buttonClass(variant, square)} ${className}`} {...rest} />;
}
