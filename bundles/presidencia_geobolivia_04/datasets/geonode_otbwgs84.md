---
type: "Dataset"
title: "Mapa de Organizaciones Territoriales de Base (OTB) del Municipio de La Paz"
description: "El Decreto Supremo Nº 23858 define a las Organizaciones Territoriales de Base como la unidad básica de carácter comunitario y vecinal, que ocupa un espacio territorial determinado y comprende una población sin diferenciación de grado de instrucción, ocupación, edad, sexo o religión, la importancia…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_otbwgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_otbwgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otbwgs84/metadata.json"
    title: "Metadatos de geonode:otbwgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otbwgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Organizaciones Territoriales de Base (OTB) del Municipio de La Paz"
    alt_label:
      - "geonode:otbwgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_otbwgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_otbwgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 371563
      sha256: "cac3aac78d54554e17b29cfe7a656844597f528304645b9b5470cb6b04ce00ba"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_otbwgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1267193
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_otbwgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 214284
      sha256: "a05f67fed6085000575cfa31380633ea4ea39c51246e66eb0d6578543596af0f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otbwgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otbwgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otbwgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.17166, -16.608958, -68.022427, -16.434466]
---

# Mapa de Organizaciones Territoriales de Base (OTB) del Municipio de La Paz

El Decreto Supremo Nº 23858 define a las Organizaciones Territoriales de Base como la unidad básica de carácter comunitario y vecinal, que ocupa un espacio territorial determinado y comprende una población sin diferenciación de grado de instrucción, ocupación, edad, sexo o religión, la importancia de la OTB reside en que éstas, de acuerdo a la normativa vigente, tienen la atribución de identificar problemas y priorizar las obras y la prestación de servicios por los Gobiernos Autónomos Municipales. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:otbwgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_otbwgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_otbwgs84)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 548
- **Extensión WGS84:** `[-68.17166, -16.608958, -68.022427, -16.434466]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otbwgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_otbwgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_otbwgs84`).
[^metadata]: Metadatos de geonode:otbwgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otbwgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otbwgs84/datapackage.json`).
