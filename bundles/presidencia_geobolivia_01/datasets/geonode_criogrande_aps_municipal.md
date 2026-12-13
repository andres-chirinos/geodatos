---
type: "Dataset"
title: "Plan Director de la Cuenca Río Grande - Áreas Protegidas Municipales_ Bolivia"
description: "El mapa muestra la georreferenciación y la información de Áreas Protegidas a nivel Municipal en la Cuenca del Plan Director del Río Grande, dato del Viceministerio de Recursos Hídricos y Riego a octubre 2016."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_aps_municipal"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criogrande_aps_municipal)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_aps_municipal/metadata.json"
    title: "Metadatos de geonode:criogrande_aps_municipal en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_aps_municipal/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Río Grande - Áreas Protegidas Municipales_ Bolivia"
    alt_label:
      - "geonode:criogrande_aps_municipal"
      - "geodatosbolivia_presidencia_geobolivia_geonode_criogrande_aps_municipal"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_aps_municipal/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 101375
      sha256: "e8443ddbdfdca98c78ffa3d973b3fbbf61efdb89d47307e4282335eff751e0c5"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_aps_municipal/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 205299
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_aps_municipal/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 43694
      sha256: "a620d562791b0d027ab9871b24bc5200c12274472fbae94e2321492d8a308dbe"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_aps_municipal/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_aps_municipal/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_aps_municipal/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.318288, -19.672342, -62.848327, -16.98974]
---

# Plan Director de la Cuenca Río Grande - Áreas Protegidas Municipales_ Bolivia

El mapa muestra la georreferenciación y la información de Áreas Protegidas a nivel Municipal en la Cuenca del Plan Director del Río Grande, dato del Viceministerio de Recursos Hídricos y Riego a octubre 2016.

## Ficha técnica

- **Capa original:** `geonode:criogrande_aps_municipal`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_criogrande_aps_municipal`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_aps_municipal)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 23
- **Extensión WGS84:** `[-66.318288, -19.672342, -62.848327, -16.98974]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_aps_municipal/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criogrande_aps_municipal) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_aps_municipal`).
[^metadata]: Metadatos de geonode:criogrande_aps_municipal en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_aps_municipal/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_aps_municipal/datapackage.json`).
