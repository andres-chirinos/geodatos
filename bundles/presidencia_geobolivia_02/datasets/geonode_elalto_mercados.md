---
type: "Dataset"
title: "Mapa de Mercados del Municipio El Alto 2015"
description: "La información geográfica muestra la ubicación y características de los Mercados del Municipio de El Alto, con sistema de referencia WGS84, proyección UTM Zona 19Sur a escala 1:1000, obtenida a través de relevamiento de campo. Información del Altas Geográfico del Municipio de El Alto presentado el…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_mercados"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_mercados)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_mercados/metadata.json"
    title: "Metadatos de geonode:elalto_mercados en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_mercados/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Mercados del Municipio El Alto 2015"
    alt_label:
      - "geonode:elalto_mercados"
      - "geodatosbolivia_presidencia_geobolivia_geonode_elalto_mercados"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_mercados/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14743
      sha256: "5f1637968193f8e61f658e5497feb699fea0c2414373320cb2b343f9dee6d4a4"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_mercados/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 33375
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_mercados/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24980
      sha256: "37f48c7ddd515bae6716e9ea413de7bfd3894a76d09db4cd65bd02ee0ecaddd4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_mercados/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_mercados/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_mercados/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.247486, -16.564465, -68.150431, -16.472742]
---

# Mapa de Mercados del Municipio El Alto 2015

La información geográfica muestra la ubicación y características de los Mercados del Municipio de El Alto, con sistema de referencia WGS84, proyección UTM Zona 19Sur a escala 1:1000, obtenida a través de relevamiento de campo. Información del Altas Geográfico del Municipio de El Alto presentado el año 2015 por la Infraestructura de Datos Espaciales - El Alto.

## Ficha técnica

- **Capa original:** `geonode:elalto_mercados`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_elalto_mercados`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_mercados)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 42
- **Extensión WGS84:** `[-68.247486, -16.564465, -68.150431, -16.472742]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_mercados/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_mercados) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_mercados`).
[^metadata]: Metadatos de geonode:elalto_mercados en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_mercados/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_mercados/datapackage.json`).
