---
type: "Dataset"
title: "cacicuschrysonotus"
description: "Capa vectorial geonode:cacicuschrysonotus de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cacicuschrysonotus"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cacicuschrysonotus)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cacicuschrysonotus/metadata.json"
    title: "Metadatos de geonode:cacicuschrysonotus en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cacicuschrysonotus/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "cacicuschrysonotus"
    alt_label:
      - "geonode:cacicuschrysonotus"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cacicuschrysonotus"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cacicuschrysonotus/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 79561
      sha256: "d0f3555450b5998b416f6f9960a4f20c7a340915911855b4494dcfe0026c4698"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cacicuschrysonotus/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1958668
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cacicuschrysonotus/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 104346
      sha256: "9b883138bbd9f1f66c035cb8b201b4b877b5619e527e0094dea3f37f6d55cf22"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cacicuschrysonotus/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cacicuschrysonotus/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cacicuschrysonotus/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.724994, -17.466664, -65.333327, -12.133331]
---

# cacicuschrysonotus

Capa vectorial geonode:cacicuschrysonotus de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:cacicuschrysonotus`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cacicuschrysonotus`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cacicuschrysonotus)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2068
- **Extensión WGS84:** `[-73.724994, -17.466664, -65.333327, -12.133331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cacicuschrysonotus/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cacicuschrysonotus) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cacicuschrysonotus`).
[^metadata]: Metadatos de geonode:cacicuschrysonotus en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cacicuschrysonotus/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cacicuschrysonotus/datapackage.json`).
