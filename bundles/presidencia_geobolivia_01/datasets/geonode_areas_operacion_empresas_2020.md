---
type: "Dataset"
title: "Áreas de operación del sitema eléctrico en Bolivia_ 2020"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion_empresas_2020"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion_empresas_2020)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_operacion_empresas_2020/metadata.json"
    title: "Metadatos de geonode:areas_operacion_empresas_2020 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_operacion_empresas_2020/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Áreas de operación del sitema eléctrico en Bolivia_ 2020"
    alt_label:
      - "geonode:areas_operacion_empresas_2020"
      - "geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion_empresas_2020"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion_empresas_2020/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5038927
      sha256: "302f02971efdc9569b645d18e714bde98847fafa51c5cb123f54383a4a4192b2"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion_empresas_2020/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9823792
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion_empresas_2020/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1052890
      sha256: "30610f62a7e31689ef1c0a7206438866c8c91b2805b9e5b636af12c7e6a7f672"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_operacion_empresas_2020/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_operacion_empresas_2020/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_operacion_empresas_2020/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.537162, -22.870322, -57.703539, -10.501822]
---

# Áreas de operación del sitema eléctrico en Bolivia_ 2020

Información gráfica de las zonas de concesión y zonas para el ejercicio de la actividad de distribución de energía eléctrica otorgada a empresas y cooperativas cuya demanda de energía es mayor a 2000 kilovatios (kv) en Bolivia, a escala 1:4.500.000. Elaborado por la Autoridad de Fiscalización de Electricidad y Tecnología Nuclear (AETN) con datos actualizados a marzo del año 2020

## Ficha técnica

- **Capa original:** `geonode:areas_operacion_empresas_2020`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion_empresas_2020`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion_empresas_2020)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 234
- **Extensión WGS84:** `[-69.537162, -22.870322, -57.703539, -10.501822]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_operacion_empresas_2020/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion_empresas_2020) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion_empresas_2020`).
[^metadata]: Metadatos de geonode:areas_operacion_empresas_2020 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_operacion_empresas_2020/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_operacion_empresas_2020/datapackage.json`).
