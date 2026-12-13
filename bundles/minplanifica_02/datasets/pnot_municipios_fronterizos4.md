---
type: "Dataset"
title: "Municipios_fronterizos4"
description: "Capa vectorial pnot:Municipios_fronterizos4 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "minplanifica"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_pnot_municipios_fronterizos4"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_pnot_municipios_fronterizos4)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_municipios_fronterizos4/metadata.json"
    title: "Metadatos de pnot:Municipios_fronterizos4 en geodatos"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipios_fronterizos4"
    alt_label:
      - "pnot:Municipios_fronterizos4"
      - "geodatosbolivia_minplanifica_pnot_municipios_fronterizos4"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_municipios_fronterizos4/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4189940
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_municipios_fronterizos4/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8976285
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/minplanifica.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Municipios_fronterizos4

Capa vectorial pnot:Municipios_fronterizos4 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `pnot:Municipios_fronterizos4`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_pnot_municipios_fronterizos4`](https://archive.org/details/geodatosbolivia_minplanifica_pnot_municipios_fronterizos4)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:404000`
- **Número de entidades:** 91

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_pnot_municipios_fronterizos4) (`https://archive.org/details/geodatosbolivia_minplanifica_pnot_municipios_fronterizos4`).
[^metadata]: Metadatos de pnot:Municipios_fronterizos4 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_municipios_fronterizos4/metadata.json`).
