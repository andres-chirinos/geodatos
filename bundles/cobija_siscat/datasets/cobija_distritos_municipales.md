---
type: "Dataset"
title: "distritos_municipales"
description: "Capa vectorial cobija:distritos_municipales de Sistema de Catastro del Gobierno Autónomo Municipal de Cobija archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "cobija_siscat"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_cobija_siscat_cobija_distritos_municipales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_cobija_siscat_cobija_distritos_municipales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_distritos_municipales/metadata.json"
    title: "Metadatos de cobija:distritos_municipales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_distritos_municipales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "distritos_municipales"
    alt_label:
      - "cobija:distritos_municipales"
      - "geodatosbolivia_cobija_siscat_cobija_distritos_municipales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_cobija_siscat_cobija_distritos_municipales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13540
      sha256: "ac5d0e28cdf418e11112443a3a6fd207194ef242f1e609369e2d8b6b4b190f13"
    - ref: "https://archive.org/download/geodatosbolivia_cobija_siscat_cobija_distritos_municipales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 39285
    - ref: "https://archive.org/download/geodatosbolivia_cobija_siscat_cobija_distritos_municipales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 29143
      sha256: "494519cdb8d47350180450b77d745156a6de2ff75c21d9064ed6a2856cc3cd89"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/cobija_siscat.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_distritos_municipales/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Catastro del Gobierno Autónomo Municipal de Cobija"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_distritos_municipales/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Catastro del Gobierno Autónomo Municipal de Cobija"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_distritos_municipales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.808253, -11.148362, -68.747855, -10.998365]
---

# distritos_municipales

Capa vectorial cobija:distritos_municipales de Sistema de Catastro del Gobierno Autónomo Municipal de Cobija archivada en Archive.org.

## Ficha técnica

- **Capa original:** `cobija:distritos_municipales`[^metadata]
- **Fuente:** [Sistema de Catastro del Gobierno Autónomo Municipal de Cobija](../services/cobija_siscat.md)
- **Ítem Archive.org:** [`geodatosbolivia_cobija_siscat_cobija_distritos_municipales`](https://archive.org/details/geodatosbolivia_cobija_siscat_cobija_distritos_municipales)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-68.808253, -11.148362, -68.747855, -10.998365]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_distritos_municipales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_cobija_siscat_cobija_distritos_municipales) (`https://archive.org/details/geodatosbolivia_cobija_siscat_cobija_distritos_municipales`).
[^metadata]: Metadatos de cobija:distritos_municipales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_distritos_municipales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_distritos_municipales/datapackage.json`).
