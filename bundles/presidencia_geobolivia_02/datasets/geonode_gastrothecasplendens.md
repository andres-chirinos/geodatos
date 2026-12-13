---
type: "Dataset"
title: "gastrothecasplendens"
description: "Capa vectorial geonode:gastrothecasplendens de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gastrothecasplendens"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_gastrothecasplendens)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gastrothecasplendens/metadata.json"
    title: "Metadatos de geonode:gastrothecasplendens en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gastrothecasplendens/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "gastrothecasplendens"
    alt_label:
      - "geonode:gastrothecasplendens"
      - "geodatosbolivia_presidencia_geobolivia_geonode_gastrothecasplendens"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gastrothecasplendens/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7114
      sha256: "9008a4cec0f8f9d7a5ee31281dc0678fae612c9d0cf1e81386800ef2589a317d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gastrothecasplendens/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 95470
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gastrothecasplendens/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 31496
      sha256: "1556955768f9465bcc15ca2610206f122b5acb58087e279853f89ccebde7267b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gastrothecasplendens/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gastrothecasplendens/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gastrothecasplendens/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.524994, -17.958331, -64.149994, -17.624998]
---

# gastrothecasplendens

Capa vectorial geonode:gastrothecasplendens de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:gastrothecasplendens`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_gastrothecasplendens`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gastrothecasplendens)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 152
- **Extensión WGS84:** `[-64.524994, -17.958331, -64.149994, -17.624998]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gastrothecasplendens/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_gastrothecasplendens) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gastrothecasplendens`).
[^metadata]: Metadatos de geonode:gastrothecasplendens en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gastrothecasplendens/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gastrothecasplendens/datapackage.json`).
