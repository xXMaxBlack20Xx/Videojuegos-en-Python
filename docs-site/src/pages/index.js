import clsx from 'clsx';
import Link from '@docusaurus/Link';
import Layout from '@theme/Layout';
import Heading from '@theme/Heading';
import styles from './index.module.css';

const highlights = [
  {
    title: 'Objetivo del juego',
    description:
      'Recolectar 20 huevos dentro de tres guaridas mientras los dragones alternan entre dormir y despertar.',
    to: '/docs/intro',
  },
  {
    title: 'Flujo de codigo',
    description:
      'Separacion entre dibujo, actualizacion por frame, temporizadores y colisiones.',
    to: '/docs/flujo-del-juego',
  },
  {
    title: 'Cambios y variantes',
    description:
      'Comparacion entre la primera parte, el juego completo y la version de hacks/tweaks.',
    to: '/docs/variantes',
  },
];

function HomepageHeader() {
  return (
    <header className={styles.hero}>
      <div className={styles.heroContent}>
        <div>
          <Heading as="h1" className={styles.title}>
            Sleeping Dragons
          </Heading>
          <p className={styles.subtitle}>
            Documentacion navegable para entender, ejecutar y presentar el juego
            desarrollado con Pygame Zero.
          </p>
          <div className={styles.actions}>
            <Link className="button button--primary button--lg" to="/docs/intro">
              Leer documentacion
            </Link>
            <Link className="button button--secondary button--lg" to="/docs/ejecucion">
              Ejecutar el juego
            </Link>
          </div>
        </div>
        <div className={styles.assetStrip} aria-label="Assets del juego">
          <img src="/img/one-egg.png" alt="Un huevo" />
          <img src="/img/two-eggs.png" alt="Dos huevos" />
          <img src="/img/three-eggs.png" alt="Tres huevos" />
        </div>
      </div>
    </header>
  );
}

function HighlightCard({title, description, to}) {
  return (
    <Link className={clsx('card', styles.cardLink)} to={to}>
      <div className="card__body">
        <Heading as="h2">{title}</Heading>
        <p>{description}</p>
      </div>
    </Link>
  );
}

export default function Home() {
  return (
    <Layout
      title="Sleeping Dragons"
      description="Documentacion del juego Sleeping Dragons">
      <HomepageHeader />
      <main className={styles.main}>
        <section className={styles.grid}>
          {highlights.map((item) => (
            <HighlightCard key={item.title} {...item} />
          ))}
        </section>
      </main>
    </Layout>
  );
}
