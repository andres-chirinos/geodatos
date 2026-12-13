---
type: "Dataset"
title: "gastrothecatestudinea"
description: "Capa vectorial geonode:gastrothecatestudinea de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gastrothecatestudinea"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_gastrothecatestudinea)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gastrothecatestudinea/metadata.json"
    title: "Metadatos de geonode:gastrothecatestudinea en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gastrothecatestudinea/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "gastrothecatestudinea"
    alt_label:
      - "geonode:gastrothecatestudinea"
      - "geodatosbolivia_presidencia_geobolivia_geonode_gastrothecatestudinea"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gastrothecatestudinea/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 323749
      sha256: "27f6f535c7e7749aa8d730262ae47ccd74d38cafc6358bf5975bb62182233ff9"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gastrothecatestudinea/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8952439
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gastrothecatestudinea/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 520715
      sha256: "cac5589f5d3e6e8ace180d0ae7f3be2252f22a26d7ab30c9bad575233fc41742"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gastrothecatestudinea/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gastrothecatestudinea/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gastrothecatestudinea/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-78.749995, -17.899998, -64.483327, -5.08333]
---

# gastrothecatestudinea

Capa vectorial geonode:gastrothecatestudinea de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:gastrothecatestudinea`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_gastrothecatestudinea`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gastrothecatestudinea)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 10492
- **Extensión WGS84:** `[-78.749995, -17.899998, -64.483327, -5.08333]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gastrothecatestudinea/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_gastrothecatestudinea) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gastrothecatestudinea`).
[^metadata]: Metadatos de geonode:gastrothecatestudinea en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gastrothecatestudinea/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gastrothecatestudinea/datapackage.json`).
