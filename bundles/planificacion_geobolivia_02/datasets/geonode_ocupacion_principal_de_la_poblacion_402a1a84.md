---
type: "Dataset"
title: "Ocupación Principal de la Población Según Macrodistrito, Anuario Estadístico (2018)"
description: "Información geoespacial sobre el porcentaje de la población ocupada según su ocupación principal, (industria manufacturera, venta y reparaciones, transporte, servicios inmobiliarios y de alquiler, administración pública defensa y seguridad social, educación) según macrodistritos. Elaborado por la D…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ocupacion_principal_de_la_poblacion_402a1a84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ocupacion_principal_de_la_poblacion_402a1a84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ocupacion_principal_de_la_poblacion_402a1a84/metadata.json"
    title: "Metadatos de geonode:ocupacion_principal_de_la_poblacion_402a1a84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ocupacion_principal_de_la_poblacion_402a1a84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ocupación Principal de la Población Según Macrodistrito, Anuario Estadístico (2018)"
    alt_label:
      - "geonode:ocupacion_principal_de_la_poblacion_402a1a84"
      - "geodatosbolivia_planificacion_geobolivia_geonode_ocupacion_principal_de_la_poblacion_402a1a84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ocupacion_principal_de_la_poblacion_402a1a84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 105087
      sha256: "49d77bb1947e43afcaff1abe4c81f6f8396057b18f4038447b10f30a1ac4c7df"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ocupacion_principal_de_la_poblacion_402a1a84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 389494
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ocupacion_principal_de_la_poblacion_402a1a84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 48699
      sha256: "78f461dd195c0bdc0ce7c838b2d768c1a38351afe73f7575e3ff63802a6da46f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ocupacion_principal_de_la_poblacion_402a1a84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ocupacion_principal_de_la_poblacion_402a1a84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ocupacion_principal_de_la_poblacion_402a1a84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.261104, -16.608977, -67.623439, -15.496734]
---

# Ocupación Principal de la Población Según Macrodistrito, Anuario Estadístico (2018)

Información geoespacial sobre el porcentaje de la población ocupada según su ocupación principal, (industria manufacturera, venta y reparaciones, transporte, servicios inmobiliarios y de alquiler, administración pública defensa y seguridad social, educación) según macrodistritos. Elaborado por la Dirección de Investigación e Información Municipal. Dato obtenido de su geoportal IDE La Paz en el mes de octubre 2022.

## Ficha técnica

- **Capa original:** `geonode:ocupacion_principal_de_la_poblacion_402a1a84`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_ocupacion_principal_de_la_poblacion_402a1a84`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ocupacion_principal_de_la_poblacion_402a1a84)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-68.261104, -16.608977, -67.623439, -15.496734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ocupacion_principal_de_la_poblacion_402a1a84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ocupacion_principal_de_la_poblacion_402a1a84) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ocupacion_principal_de_la_poblacion_402a1a84`).
[^metadata]: Metadatos de geonode:ocupacion_principal_de_la_poblacion_402a1a84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ocupacion_principal_de_la_poblacion_402a1a84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ocupacion_principal_de_la_poblacion_402a1a84/datapackage.json`).
