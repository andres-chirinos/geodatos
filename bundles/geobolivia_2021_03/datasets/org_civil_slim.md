---
type: "Dataset"
title: "Servicios legales integrales municipales"
description: "Localización de los Servicios Legales Integrales (SLIM) que brindan servicios de atención en casos de violencia hacia las mujeres y trata de personas en Bolivia. Elaborado por La Alianza Libres Sin Violencia una iniciativa interinstitucional conformada por más de 50 organizaciones e instituciones d…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_org_civil.slim"
    title: "Ítem archivado en Archive.org (geobolivia_org_civil.slim)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv"
    title: "Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv)"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2021-04-28T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Servicios legales integrales municipales"
    alt_label:
      - "org_civil:slim"
      - "geobolivia_org_civil.slim"
  distributions:
    - ref: "https://archive.org/download/geobolivia_org_civil.slim/org_civil:slim.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 163132
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Servicios legales integrales municipales

Localización  de los Servicios Legales Integrales (SLIM) que brindan servicios de atención en casos de violencia hacia las mujeres y trata de personas en Bolivia.
Elaborado por La Alianza Libres Sin Violencia una iniciativa interinstitucional conformada por más de 50 organizaciones e instituciones de la sociedad civil que llevan décadas luchando por los derechos de las mujeres bolivianas, con datos actualizados a septiembre de 2015.

## Ficha técnica

- **Capa original:** `org_civil:slim`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_org_civil.slim`](https://archive.org/details/geobolivia_org_civil.slim)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_org_civil.slim) (`https://archive.org/details/geobolivia_org_civil.slim`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
