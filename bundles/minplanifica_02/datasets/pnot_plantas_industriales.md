---
type: "Dataset"
title: "plantas industriales"
description: "Capa vectorial pnot:plantas industriales de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "minplanifica"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_pnot_plantas_industriales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_pnot_plantas_industriales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_plantas_industriales/metadata.json"
    title: "Metadatos de pnot:plantas industriales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_plantas_industriales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "plantas industriales"
    alt_label:
      - "pnot:plantas industriales"
      - "geodatosbolivia_minplanifica_pnot_plantas_industriales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_plantas_industriales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 32797
      sha256: "7528058efb37777024fe07b3f11c9e9656d2a75f4f9ba83bd0135668ab23a05f"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_plantas_industriales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 142737
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_plantas_industriales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 39975
      sha256: "5540d2d9b05ee0981b205368c7413224e5509b67850b3072e9f1971f0cfa3fec"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/minplanifica.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_plantas_industriales/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_plantas_industriales/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_plantas_industriales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.250556, -22.726516, -57.7155, -10.666]
---

# plantas industriales

Capa vectorial pnot:plantas industriales de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `pnot:plantas industriales`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_pnot_plantas_industriales`](https://archive.org/details/geodatosbolivia_minplanifica_pnot_plantas_industriales)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 170
- **Extensión WGS84:** `[-69.250556, -22.726516, -57.7155, -10.666]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_plantas_industriales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_pnot_plantas_industriales) (`https://archive.org/details/geodatosbolivia_minplanifica_pnot_plantas_industriales`).
[^metadata]: Metadatos de pnot:plantas industriales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_plantas_industriales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_plantas_industriales/datapackage.json`).
