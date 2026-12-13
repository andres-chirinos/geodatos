---
type: "Dataset"
title: "Áreas de operación del sitema eléctrico en Bolivia (2020)"
description: "Información gráfica de las zonas de concesión y zonas para el ejercicio de la actividad de distribución de energía eléctrica otorgada a empresas y cooperativas cuya demanda de energía es mayor a 2000 kilovatios (kv) en Bolivia, a escala 1:4.500.000. Elaborado por la Autoridad de Fiscalización de El…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_areas_operacion_empresas_2020_95050b04"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_areas_operacion_empresas_2020_95050b04)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_operacion_empresas_2020_95050b04/metadata.json"
    title: "Metadatos de geonode:areas_operacion_empresas_2020_95050b04 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_operacion_empresas_2020_95050b04/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Áreas de operación del sitema eléctrico en Bolivia (2020)"
    alt_label:
      - "geonode:areas_operacion_empresas_2020_95050b04"
      - "geodatosbolivia_planificacion_geobolivia_geonode_areas_operacion_empresas_2020_95050b04"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_areas_operacion_empresas_2020_95050b04/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4306291
      sha256: "ca3d99fe7c2c599508ec3a575f02f773110c6755ab3dde6434f2f1c27eca06bf"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_areas_operacion_empresas_2020_95050b04/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9827194
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_areas_operacion_empresas_2020_95050b04/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1052890
      sha256: "30610f62a7e31689ef1c0a7206438866c8c91b2805b9e5b636af12c7e6a7f672"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_operacion_empresas_2020_95050b04/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_operacion_empresas_2020_95050b04/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_operacion_empresas_2020_95050b04/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.537162, -22.870322, -57.703539, -10.501822]
---

# Áreas de operación del sitema eléctrico en Bolivia (2020)

Información gráfica de las zonas de concesión y zonas para el ejercicio de la actividad de distribución de energía eléctrica otorgada a empresas y cooperativas cuya demanda de energía es mayor a 2000 kilovatios (kv) en Bolivia, a escala 1:4.500.000. Elaborado por la Autoridad de Fiscalización de Electricidad y Tecnología Nuclear (AETN) con datos actualizados a marzo del año 2020

## Ficha técnica

- **Capa original:** `geonode:areas_operacion_empresas_2020_95050b04`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_areas_operacion_empresas_2020_95050b04`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_areas_operacion_empresas_2020_95050b04)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 234
- **Extensión WGS84:** `[-69.537162, -22.870322, -57.703539, -10.501822]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_operacion_empresas_2020_95050b04/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_areas_operacion_empresas_2020_95050b04) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_areas_operacion_empresas_2020_95050b04`).
[^metadata]: Metadatos de geonode:areas_operacion_empresas_2020_95050b04 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_operacion_empresas_2020_95050b04/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_operacion_empresas_2020_95050b04/datapackage.json`).
