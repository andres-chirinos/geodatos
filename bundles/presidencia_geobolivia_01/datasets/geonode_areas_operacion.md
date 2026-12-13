---
type: "Dataset"
title: "Áreas de operación del sistema eléctrico_ 2023"
description: "INFORMACIÓN GRÁFICA DE LAS ZONAS DE CONCESIÓN Y ZONAS PARA EL EJERCICIO DE LA ACTIVIDAD DE DISTRIBUCIÓN DE ENERGÍA ELÉCTRICA OTORGADA A EMPRESAS Y COOPERATIVAS CUYA DEMANDA DE ENERGÍA ES MAYOR A 2000 KV Y ÁREAS DE OPERACIÓN OTORGADA A EMPRESAS Y COOPERATIVAS CON DEMANDA MENOR A 2000 KV, PROYECCIÓN…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_operacion/metadata.json"
    title: "Metadatos de geonode:areas_operacion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_operacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Áreas de operación del sistema eléctrico_ 2023"
    alt_label:
      - "geonode:areas_operacion"
      - "geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4945672
      sha256: "0c20000a9421e04b36b5dfd66a6dde80b96ad9606ca9c504141f1e0e1e00f739"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9622358
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1280878
      sha256: "d706fa8da2789878afde82b31eafcb279470837ee65c3e3800a86eca92554bf2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_operacion/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_operacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_operacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.614717, -22.870322, -57.703634, -10.51953]
---

# Áreas de operación del sistema eléctrico_ 2023

INFORMACIÓN GRÁFICA DE LAS ZONAS DE CONCESIÓN Y ZONAS PARA EL EJERCICIO DE LA ACTIVIDAD DE  DISTRIBUCIÓN DE ENERGÍA ELÉCTRICA OTORGADA A EMPRESAS Y COOPERATIVAS CUYA DEMANDA DE ENERGÍA ES MAYOR A 2000 KV Y ÁREAS DE OPERACIÓN OTORGADA A EMPRESAS Y COOPERATIVAS CON DEMANDA MENOR A 2000 KV, PROYECCIÓN GEOGRÁFICA, BOLIVIA ZONAS DE CONCESIÓN Y ZONAS PARA EL EJERCICIO DE LA ACTIVIDAD DE DISTRIBUCIÓN DE ENERGIA ELÉCTRICA, ÁREAS DE OPERACIÓN, GEOGRÁFICA, BOLIVIA.  INFORMACIÓN ORIGINAL MANEJADA EN BASES DE DATOS GEOGRÁFICAS DE ESRI, EN ADMINISTRADOR DE BASE DE DATOS POSTGRESQL

## Ficha técnica

- **Capa original:** `geonode:areas_operacion`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 206
- **Extensión WGS84:** `[-69.614717, -22.870322, -57.703634, -10.51953]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_operacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion`).
[^metadata]: Metadatos de geonode:areas_operacion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_operacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_operacion/datapackage.json`).
