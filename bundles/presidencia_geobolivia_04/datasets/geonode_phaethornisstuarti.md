---
type: "Dataset"
title: "phaethornisstuarti"
description: "Capa vectorial geonode:phaethornisstuarti de GeoBolivia en Presidencia archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_phaethornisstuarti"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_phaethornisstuarti)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phaethornisstuarti/metadata.json"
    title: "Metadatos de geonode:phaethornisstuarti en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phaethornisstuarti/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "phaethornisstuarti"
    alt_label:
      - "geonode:phaethornisstuarti"
      - "geodatosbolivia_presidencia_geobolivia_geonode_phaethornisstuarti"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_phaethornisstuarti/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 255268
      sha256: "5c78d43ec181740d549599d1ac943685cf405ca266ef54d76f7696c5dc96b9a9"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_phaethornisstuarti/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6323443
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_phaethornisstuarti/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 269032
      sha256: "bbe08bc4a158b57f47b39fb857bec50739ca3d69727151e1dfc17b9516eeb784"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phaethornisstuarti/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phaethornisstuarti/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phaethornisstuarti/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-75.549995, -18.024998, -63.466661, -10.274997]
---

# phaethornisstuarti

Capa vectorial geonode:phaethornisstuarti de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:phaethornisstuarti`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_phaethornisstuarti`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_phaethornisstuarti)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 10760
- **Extensión WGS84:** `[-75.549995, -18.024998, -63.466661, -10.274997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phaethornisstuarti/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_phaethornisstuarti) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_phaethornisstuarti`).
[^metadata]: Metadatos de geonode:phaethornisstuarti en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phaethornisstuarti/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phaethornisstuarti/datapackage.json`).
