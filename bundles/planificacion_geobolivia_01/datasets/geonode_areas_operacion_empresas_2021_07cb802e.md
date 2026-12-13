---
type: "Dataset"
title: "Áreas de operación del sistema eléctrico en Bolivia (2021)"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_areas_operacion_empresas_2021_07cb802e"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_areas_operacion_empresas_2021_07cb802e)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_operacion_empresas_2021_07cb802e/metadata.json"
    title: "Metadatos de geonode:areas_operacion_empresas_2021_07cb802e en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_operacion_empresas_2021_07cb802e/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Áreas de operación del sistema eléctrico en Bolivia (2021)"
    alt_label:
      - "geonode:areas_operacion_empresas_2021_07cb802e"
      - "geodatosbolivia_planificacion_geobolivia_geonode_areas_operacion_empresas_2021_07cb802e"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_areas_operacion_empresas_2021_07cb802e/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3404102
      sha256: "556f81aeb9c1996adf5ae8410ba7084e6f83b15f8cc5e255c7f7840387c19c21"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_areas_operacion_empresas_2021_07cb802e/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7543670
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_areas_operacion_empresas_2021_07cb802e/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1048780
      sha256: "9d12205dabd87f97994ee014883157a96d78b024a33758950951cad992c0f6d2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_operacion_empresas_2021_07cb802e/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_operacion_empresas_2021_07cb802e/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_operacion_empresas_2021_07cb802e/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.604529, -22.870306, -57.703628, -10.535081]
---

# Áreas de operación del sistema eléctrico en Bolivia (2021)

Información gráfica de las zonas de concesión y zonas para el ejercicio de la actividad de distribución de energía eléctrica otorgada a empresas y cooperativas cuya demanda de energía es mayor a 2000 kilovatios (kv) en Bolivia, a escala 1:4.500.000. Elaborado por la Autoridad de Fiscalización de Electricidad y Tecnología Nuclear (AETN) con datos de la gestión 2021

## Ficha técnica

- **Capa original:** `geonode:areas_operacion_empresas_2021_07cb802e`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_areas_operacion_empresas_2021_07cb802e`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_areas_operacion_empresas_2021_07cb802e)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 212
- **Extensión WGS84:** `[-69.604529, -22.870306, -57.703628, -10.535081]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_operacion_empresas_2021_07cb802e/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_areas_operacion_empresas_2021_07cb802e) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_areas_operacion_empresas_2021_07cb802e`).
[^metadata]: Metadatos de geonode:areas_operacion_empresas_2021_07cb802e en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_operacion_empresas_2021_07cb802e/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_operacion_empresas_2021_07cb802e/datapackage.json`).
