---
type: "Dataset"
title: "Áreas de operación del sistema eléctrico en Bolivia_ 2018"
description: "Información gráfica de las zonas de concesión y zonas para el ejercicio de la actividad de distribución de energía eléctrica otorgada a empresas y cooperativas cuya demanda de energía es mayor a 2000 kilovatios (kv) en Bolivia, a escala 1:4.500.000. Elaborado por la Autoridad de Fiscalización y Con…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion_empresas_2018"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion_empresas_2018)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_operacion_empresas_2018/metadata.json"
    title: "Metadatos de geonode:areas_operacion_empresas_2018 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_operacion_empresas_2018/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Áreas de operación del sistema eléctrico en Bolivia_ 2018"
    alt_label:
      - "geonode:areas_operacion_empresas_2018"
      - "geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion_empresas_2018"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion_empresas_2018/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3594283
      sha256: "02c89b84e3f1fdbb02eb3f30f4b161c553c829251453e3bab982eb0b0a6f08a7"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion_empresas_2018/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6993137
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion_empresas_2018/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 935193
      sha256: "ca13dc39969fab577a64148fcf9f35a3aedfa19431e81a8764554997ee9e1bcd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_operacion_empresas_2018/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_operacion_empresas_2018/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_operacion_empresas_2018/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.537162, -22.870911, -57.703625, -10.501822]
---

# Áreas de operación del sistema eléctrico en Bolivia_ 2018

Información gráfica de las zonas de concesión y zonas para el ejercicio de la actividad de distribución de energía eléctrica otorgada a empresas y cooperativas cuya demanda de energía es mayor a 2000 kilovatios (kv) en Bolivia, a escala 1:4.500.000. Elaborado por la Autoridad de Fiscalización y Control Social de Electricidad (AE) con datos actualizados a marzo del año 2018.

## Ficha técnica

- **Capa original:** `geonode:areas_operacion_empresas_2018`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion_empresas_2018`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion_empresas_2018)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 240
- **Extensión WGS84:** `[-69.537162, -22.870911, -57.703625, -10.501822]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_operacion_empresas_2018/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion_empresas_2018) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion_empresas_2018`).
[^metadata]: Metadatos de geonode:areas_operacion_empresas_2018 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_operacion_empresas_2018/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_operacion_empresas_2018/datapackage.json`).
