---
type: "Dataset"
title: "bufofissipes"
description: "Capa vectorial geonode:bufofissipes de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bufofissipes"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_bufofissipes)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bufofissipes/metadata.json"
    title: "Metadatos de geonode:bufofissipes en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bufofissipes/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "bufofissipes"
    alt_label:
      - "geonode:bufofissipes"
      - "geodatosbolivia_presidencia_geobolivia_geonode_bufofissipes"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bufofissipes/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 71119
      sha256: "09e08075210295cc0bbfefa79e45a7d533807b6ce407d53f36b9268cd3eece26"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bufofissipes/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1881908
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bufofissipes/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 102135
      sha256: "121ad69145784cf5dcf5be77efe14d4913819c6a0d9a00a81b64d16ec4361863"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bufofissipes/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bufofissipes/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bufofissipes/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.533328, -17.633331, -64.558327, -13.399998]
---

# bufofissipes

Capa vectorial geonode:bufofissipes de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:bufofissipes`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_bufofissipes`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bufofissipes)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1676
- **Extensión WGS84:** `[-70.533328, -17.633331, -64.558327, -13.399998]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bufofissipes/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_bufofissipes) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bufofissipes`).
[^metadata]: Metadatos de geonode:bufofissipes en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bufofissipes/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bufofissipes/datapackage.json`).
