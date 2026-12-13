---
type: "Dataset"
title: "Mapa de las Organizaciones Territoriales de Base - OTB de Zongo en el Municipio de La Paz"
description: "El mapa presenta información de la distribución de las Organizaciones Territoriales de Base (OTB), como la unidad básica de carácter comunitario, que ocupa un espacio territorial determinado y comprende una población sin diferenciación de grado de instrucción, ocupación, edad, sexo o religión, la i…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_otb_zongowgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_otb_zongowgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_zongowgs84/metadata.json"
    title: "Metadatos de geonode:otb_zongowgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_zongowgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de las Organizaciones Territoriales de Base - OTB de Zongo en el Municipio de La Paz"
    alt_label:
      - "geonode:otb_zongowgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_otb_zongowgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_otb_zongowgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 116706
      sha256: "bd9508174c430d1f89b229d4972e0eb8b3d3c386780fc82e1403192ad26c52ea"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_otb_zongowgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 345317
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_otb_zongowgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 101361
      sha256: "94896b5ec3b3a5cbba5837acb91bd3f0d723d4964f54f0ee7e7c4fe570c68ed6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_zongowgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_zongowgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_zongowgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.261256, -16.559674, -67.623648, -15.497]
---

# Mapa de las Organizaciones Territoriales de Base - OTB de Zongo en el Municipio de La Paz

El mapa presenta información de la distribución de las Organizaciones Territoriales de Base (OTB), como la unidad básica de carácter comunitario, que ocupa un espacio territorial determinado y comprende una población sin diferenciación de grado de instrucción, ocupación, edad, sexo o religión, la importancia de la OTB reside en que éstas, de acuerdo a la normativa vigente, tienen la atribución de identificar problemas y priorizar las obras y la prestación de servicios por los Gobiernos Autónomos Municipales. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:otb_zongowgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_otb_zongowgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_otb_zongowgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 89
- **Extensión WGS84:** `[-68.261256, -16.559674, -67.623648, -15.497]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_zongowgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_otb_zongowgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_otb_zongowgs84`).
[^metadata]: Metadatos de geonode:otb_zongowgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_zongowgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_zongowgs84/datapackage.json`).
