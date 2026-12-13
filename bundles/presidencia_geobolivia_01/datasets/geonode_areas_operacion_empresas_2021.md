---
type: "Dataset"
title: "Áreas de operación del sistema eléctrico en Bolivia_ 2021"
description: "Información gráfica de las zonas de concesión y zonas para el ejercicio de la actividad de distribución de energía eléctrica otorgada a empresas y cooperativas cuya demanda de energía es mayor a 2000 kilovatios (kv) en Bolivia, a escala 1:4.500.000. Elaborado por la Autoridad de Fiscalización de El…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion_empresas_2021"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion_empresas_2021)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_operacion_empresas_2021/metadata.json"
    title: "Metadatos de geonode:areas_operacion_empresas_2021 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_operacion_empresas_2021/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Áreas de operación del sistema eléctrico en Bolivia_ 2021"
    alt_label:
      - "geonode:areas_operacion_empresas_2021"
      - "geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion_empresas_2021"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion_empresas_2021/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3884465
      sha256: "7f50d0258c027b9b8d6594c954aa4a77a64668e70fb4ee3e8dcf4d805980c001"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion_empresas_2021/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7540569
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion_empresas_2021/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1048960
      sha256: "382842f00c73ae2b365027c113d9d1515fad2f8e16c76246e24e43cf8acfcc3f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_operacion_empresas_2021/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_operacion_empresas_2021/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_operacion_empresas_2021/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.604529, -22.870306, -57.703628, -10.535081]
---

# Áreas de operación del sistema eléctrico en Bolivia_ 2021

Información gráfica de las zonas de concesión y zonas para el ejercicio de la actividad de distribución de energía eléctrica otorgada a empresas y cooperativas cuya demanda de energía es mayor a 2000 kilovatios (kv) en Bolivia, a escala 1:4.500.000. Elaborado por la Autoridad de Fiscalización de Electricidad y Tecnología Nuclear (AETN) con datos de la gestión 2021

## Ficha técnica

- **Capa original:** `geonode:areas_operacion_empresas_2021`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion_empresas_2021`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion_empresas_2021)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 212
- **Extensión WGS84:** `[-69.604529, -22.870306, -57.703628, -10.535081]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_operacion_empresas_2021/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion_empresas_2021) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion_empresas_2021`).
[^metadata]: Metadatos de geonode:areas_operacion_empresas_2021 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_operacion_empresas_2021/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_operacion_empresas_2021/datapackage.json`).
