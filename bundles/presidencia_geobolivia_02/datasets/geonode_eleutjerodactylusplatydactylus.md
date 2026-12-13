---
type: "Dataset"
title: "eleutjerodactylusplatydactylus"
description: "Capa vectorial geonode:eleutjerodactylusplatydactylus de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_eleutjerodactylusplatydactylus"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_eleutjerodactylusplatydactylus)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutjerodactylusplatydactylus/metadata.json"
    title: "Metadatos de geonode:eleutjerodactylusplatydactylus en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutjerodactylusplatydactylus/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "eleutjerodactylusplatydactylus"
    alt_label:
      - "geonode:eleutjerodactylusplatydactylus"
      - "geodatosbolivia_presidencia_geobolivia_geonode_eleutjerodactylusplatydactylus"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_eleutjerodactylusplatydactylus/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 248802
      sha256: "bae85a7e62a829561e8db4cb84b76f2adc1de6a485b31962bb97b3b639feb0d6"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_eleutjerodactylusplatydactylus/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7857696
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_eleutjerodactylusplatydactylus/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 436695
      sha256: "f15e6be4e5298df3b0b91d810a3fea6d749d05c3cd6f4476906ef27ba5b34873"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutjerodactylusplatydactylus/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutjerodactylusplatydactylus/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutjerodactylusplatydactylus/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-76.441661, -18.374998, -63.433327, -9.274997]
---

# eleutjerodactylusplatydactylus

Capa vectorial geonode:eleutjerodactylusplatydactylus de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:eleutjerodactylusplatydactylus`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_eleutjerodactylusplatydactylus`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_eleutjerodactylusplatydactylus)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9568
- **Extensión WGS84:** `[-76.441661, -18.374998, -63.433327, -9.274997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutjerodactylusplatydactylus/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_eleutjerodactylusplatydactylus) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_eleutjerodactylusplatydactylus`).
[^metadata]: Metadatos de geonode:eleutjerodactylusplatydactylus en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutjerodactylusplatydactylus/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutjerodactylusplatydactylus/datapackage.json`).
