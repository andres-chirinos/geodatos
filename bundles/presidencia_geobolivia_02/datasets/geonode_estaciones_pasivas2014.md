---
type: "Dataset"
title: "estaciones_pasivas2014"
description: "Capa vectorial geonode:estaciones_pasivas2014 de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_estaciones_pasivas2014"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_estaciones_pasivas2014)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estaciones_pasivas2014/metadata.json"
    title: "Metadatos de geonode:estaciones_pasivas2014 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estaciones_pasivas2014/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "estaciones_pasivas2014"
    alt_label:
      - "geonode:estaciones_pasivas2014"
      - "geodatosbolivia_presidencia_geobolivia_geonode_estaciones_pasivas2014"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_estaciones_pasivas2014/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11347
      sha256: "e0c8f01c1c4e258fcbde64d71cfea44954cb6624a436b5cafeb43b7637bb311d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_estaciones_pasivas2014/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 36344
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_estaciones_pasivas2014/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 29811
      sha256: "f5d59605fd0cd0c783d14623d20be3ad639fb639e8a00d7593b28b5783f552af"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estaciones_pasivas2014/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estaciones_pasivas2014/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estaciones_pasivas2014/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.43557, -22.32286, -57.75522, -10.38847]
---

# estaciones_pasivas2014

Capa vectorial geonode:estaciones_pasivas2014 de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:estaciones_pasivas2014`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_estaciones_pasivas2014`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_estaciones_pasivas2014)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 127
- **Extensión WGS84:** `[-69.43557, -22.32286, -57.75522, -10.38847]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estaciones_pasivas2014/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_estaciones_pasivas2014) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_estaciones_pasivas2014`).
[^metadata]: Metadatos de geonode:estaciones_pasivas2014 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estaciones_pasivas2014/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estaciones_pasivas2014/datapackage.json`).
