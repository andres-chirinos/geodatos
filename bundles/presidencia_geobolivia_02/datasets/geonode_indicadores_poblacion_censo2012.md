---
type: "Dataset"
title: "Indicadores Municipales de Población_ Bolivia 2012"
description: "El mapa muestra los indicadores municipales de población como ser; población empadronada para los censos 2001 y 2012, tasa de migración interna neta 2001 - 2012, tasa anual de crecimiento intercensal 2001-2012 e índice de masculinidad, elaborado en base a los datos del Censo 2012 por GeoBolivia y c…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_indicadores_poblacion_censo2012"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_indicadores_poblacion_censo2012)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indicadores_poblacion_censo2012/metadata.json"
    title: "Metadatos de geonode:indicadores_poblacion_censo2012 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indicadores_poblacion_censo2012/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Indicadores Municipales de Población_ Bolivia 2012"
    alt_label:
      - "geonode:indicadores_poblacion_censo2012"
      - "geodatosbolivia_presidencia_geobolivia_geonode_indicadores_poblacion_censo2012"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_indicadores_poblacion_censo2012/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7440523
      sha256: "e510330d448e78b7ccdbd310e1aaf0cde7ccf9437e8a47ff8e79f49f15a6d418"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_indicadores_poblacion_censo2012/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 19852209
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_indicadores_poblacion_censo2012/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1245871
      sha256: "3889e40cb591f19dec300038fb4087d2f93a046af27f141dfc468f64f5554db4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indicadores_poblacion_censo2012/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indicadores_poblacion_censo2012/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indicadores_poblacion_censo2012/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Indicadores Municipales de Población_ Bolivia 2012

El mapa muestra los indicadores municipales de población como ser; población empadronada para los censos 2001 y 2012, tasa de migración interna neta 2001 - 2012, tasa anual de crecimiento intercensal 2001-2012 e índice de masculinidad, elaborado en base a los datos del Censo 2012 por GeoBolivia y con datos obtenidos del Instituto Nacional de Estadística. Cabe mencionar que los límites municipales solo son de carácter "referencial" y no tiene ningún valor jurídico legal.

## Ficha técnica

- **Capa original:** `geonode:indicadores_poblacion_censo2012`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_indicadores_poblacion_censo2012`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_indicadores_poblacion_censo2012)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 339
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indicadores_poblacion_censo2012/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_indicadores_poblacion_censo2012) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_indicadores_poblacion_censo2012`).
[^metadata]: Metadatos de geonode:indicadores_poblacion_censo2012 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indicadores_poblacion_censo2012/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indicadores_poblacion_censo2012/datapackage.json`).
