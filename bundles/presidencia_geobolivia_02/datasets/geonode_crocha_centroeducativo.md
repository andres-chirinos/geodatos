---
type: "Dataset"
title: "Plan Director Cuenca Río Rocha - Centros Educativos_ Bolivia"
description: "El mapa muestra la localización de 907 centros educativos que se hallan en la Cuenca del Río Rocha del Departamento de Cochabamba, información obtenida del Viceministerio de Recursos Hídricos y Riego, ha marzo del 2016."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crocha_centroeducativo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_crocha_centroeducativo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_centroeducativo/metadata.json"
    title: "Metadatos de geonode:crocha_centroeducativo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_centroeducativo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Rocha - Centros Educativos_ Bolivia"
    alt_label:
      - "geonode:crocha_centroeducativo"
      - "geodatosbolivia_presidencia_geobolivia_geonode_crocha_centroeducativo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crocha_centroeducativo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 103407
      sha256: "17303adcc41f45e5e7c8abcf0fa02fd8d09d3bfafc04e94546ff06cf6a4877db"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crocha_centroeducativo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 653781
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crocha_centroeducativo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 43839
      sha256: "5aff834510e3c0199640afcf4f9da6b94ff87f8d60038d587b8620f538ac1f13"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_centroeducativo/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_centroeducativo/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_centroeducativo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.492185, -17.831594, -65.617503, -17.273553]
---

# Plan Director Cuenca Río Rocha - Centros Educativos_ Bolivia

El mapa muestra la localización de 907 centros educativos que se hallan en la Cuenca del Río Rocha del Departamento de Cochabamba, información obtenida del Viceministerio de Recursos Hídricos y Riego, ha marzo del 2016.

## Ficha técnica

- **Capa original:** `geonode:crocha_centroeducativo`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_crocha_centroeducativo`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crocha_centroeducativo)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 907
- **Extensión WGS84:** `[-66.492185, -17.831594, -65.617503, -17.273553]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_centroeducativo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_crocha_centroeducativo) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crocha_centroeducativo`).
[^metadata]: Metadatos de geonode:crocha_centroeducativo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_centroeducativo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_centroeducativo/datapackage.json`).
