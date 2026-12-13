---
type: "Dataset"
title: "Mapa de tasa neta de migracion por provincias en Bolivia_ 2002"
description: "Este mapa temático muestra que las mayores tasas de expulsión migratoria están localizadas principalmente en los departamentos de Oruro, Potosi, Chuquisaca, Sur de La Paz y Cochabamba cuyos emigrantes se dirigen a los principales centros urbanos . Este mapa fue elaborado por la Unidad de Ordenamien…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_saldomigratorio"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_saldomigratorio)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_saldomigratorio/metadata.json"
    title: "Metadatos de geonode:saldomigratorio en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_saldomigratorio/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de tasa neta de migracion por provincias en Bolivia_ 2002"
    alt_label:
      - "geonode:saldomigratorio"
      - "geodatosbolivia_presidencia_geobolivia_geonode_saldomigratorio"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_saldomigratorio/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 798000
      sha256: "7f36c557276a90873a3989bda47ec67d75cab4d9a9c8ad1e213a52724cb4a077"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_saldomigratorio/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1833606
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_saldomigratorio/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 198810
      sha256: "2fb02415303bf9f032535f65cbaebee0393dc53a28e662348b9d90978f2f57e8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_saldomigratorio/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_saldomigratorio/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_saldomigratorio/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.656309, -22.898313, -57.475271, -9.652377]
---

# Mapa de tasa neta de migracion por provincias en Bolivia_ 2002

Este mapa temático muestra que las mayores tasas de expulsión migratoria están localizadas principalmente en los departamentos de Oruro, Potosi, Chuquisaca, Sur de La Paz y Cochabamba cuyos emigrantes se dirigen a los principales centros urbanos . Este mapa fue elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:saldomigratorio`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_saldomigratorio`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_saldomigratorio)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 26
- **Extensión WGS84:** `[-69.656309, -22.898313, -57.475271, -9.652377]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_saldomigratorio/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_saldomigratorio) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_saldomigratorio`).
[^metadata]: Metadatos de geonode:saldomigratorio en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_saldomigratorio/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_saldomigratorio/datapackage.json`).
