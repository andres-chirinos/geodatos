---
type: "Dataset"
title: "Localización Oficinas del Prorevi, Bolivia (2018)"
description: "Información geoespacial de la localización de las 9 oficinas del \"Programa de Regularización de Derecho Propietario sobre Vivienda\" (PROREVI) en el territorio nacional. El objetivo del PROREVI es regularizar el Derecho Propietario de las personas naturales que se encuentran en posesión continua, pú…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_oficina_prorevi2018_0d9de2c0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_oficina_prorevi2018_0d9de2c0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficina_prorevi2018_0d9de2c0/metadata.json"
    title: "Metadatos de geonode:oficina_prorevi2018_0d9de2c0 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficina_prorevi2018_0d9de2c0/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización Oficinas del Prorevi, Bolivia (2018)"
    alt_label:
      - "geonode:oficina_prorevi2018_0d9de2c0"
      - "geodatosbolivia_planificacion_geobolivia_geonode_oficina_prorevi2018_0d9de2c0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_oficina_prorevi2018_0d9de2c0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4222
      sha256: "7fe90f281e5fa08d3f9b12d1a8df8292546e78fa4092d0fbbd90db9caf0a1f68"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_oficina_prorevi2018_0d9de2c0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3741
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_oficina_prorevi2018_0d9de2c0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22142
      sha256: "c3f31dd1008c2dc140414e485e05fc411ca8ff4ffd6310e463a8fac914d9a7ff"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficina_prorevi2018_0d9de2c0/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficina_prorevi2018_0d9de2c0/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficina_prorevi2018_0d9de2c0/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.75541, -21.53856, -63.1802, -11.01433]
---

# Localización Oficinas del Prorevi, Bolivia (2018)

Información geoespacial de la localización de las 9 oficinas del "Programa de Regularización de Derecho Propietario sobre Vivienda" (PROREVI) en el territorio nacional. El objetivo del PROREVI es regularizar el Derecho Propietario de las personas naturales que se encuentran en posesión continua, pública, pacífica y de buena fe de un bien inmueble destinado a vivienda, ubicada dentro del radio o área urbana. El Programa de Regularización del Derecho Propietario Sobre Bienes Inmuebles Urbanos Destinados a Vivienda – PROREVI, esta bajo la tuición del Ministerio de Obras Públicas Servicios y Vivienda a través del Viceministerio de Vivienda y Urbanismo, tiene las siguientes funciones: a) Difundir los objetivos, alcances y resultados del proceso de regularización; b) Asistencia técnica, capacitación y asesoramiento a los actores involucrados en el proceso de regularización; c) Seguimiento a los procesos de regularización; d) Diseño, creación e implementación del Sistema Informático de Registro; e) Verificar la información a objeto de evitar la doble regularización. Información obtenida del PROREVI, actualizado a junio del 2018.

## Ficha técnica

- **Capa original:** `geonode:oficina_prorevi2018_0d9de2c0`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_oficina_prorevi2018_0d9de2c0`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_oficina_prorevi2018_0d9de2c0)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-68.75541, -21.53856, -63.1802, -11.01433]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficina_prorevi2018_0d9de2c0/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_oficina_prorevi2018_0d9de2c0) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_oficina_prorevi2018_0d9de2c0`).
[^metadata]: Metadatos de geonode:oficina_prorevi2018_0d9de2c0 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficina_prorevi2018_0d9de2c0/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficina_prorevi2018_0d9de2c0/datapackage.json`).
