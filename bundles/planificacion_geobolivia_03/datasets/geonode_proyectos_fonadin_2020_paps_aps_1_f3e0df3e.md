---
type: "Dataset"
title: "Proyectos Cofinanciados por el FONADIN a través de Convenios PAPS II, APS-SA, Bolivia"
description: "Esta capa de información geográfica muestra los proyectos cofinanciados por el FONADIN a través de los convenios de financiamiento Programa de Apoyo a la Política Sectorial para implementar la Estrategia Nacional de Desarrollo Integral con Coca (PAPS II) y programa de Apoyo Presupuestario Sectorial…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_proyectos_fonadin_2020_paps_aps_1_f3e0df3e"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_proyectos_fonadin_2020_paps_aps_1_f3e0df3e)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_fonadin_2020_paps_aps_1_f3e0df3e/metadata.json"
    title: "Metadatos de geonode:proyectos_fonadin_2020_paps_aps_1_f3e0df3e en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_fonadin_2020_paps_aps_1_f3e0df3e/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyectos Cofinanciados por el FONADIN a través de Convenios PAPS II, APS-SA, Bolivia"
    alt_label:
      - "geonode:proyectos_fonadin_2020_paps_aps_1_f3e0df3e"
      - "geodatosbolivia_planificacion_geobolivia_geonode_proyectos_fonadin_2020_paps_aps_1_f3e0df3e"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_proyectos_fonadin_2020_paps_aps_1_f3e0df3e/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 80905
      sha256: "afd8a117df8ca4380ad73198800f288e3616ec9e0dba2ff0fcbe7f45f8c6502e"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_proyectos_fonadin_2020_paps_aps_1_f3e0df3e/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 781980
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_proyectos_fonadin_2020_paps_aps_1_f3e0df3e/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 62211
      sha256: "24fee55142a2a97045252215ccc3cf3a7653d8b21502b64a620f9ffc8067df60"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_fonadin_2020_paps_aps_1_f3e0df3e/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_fonadin_2020_paps_aps_1_f3e0df3e/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_fonadin_2020_paps_aps_1_f3e0df3e/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.836661, -18.860643, -64.230844, -15.410977]
---

# Proyectos Cofinanciados por el FONADIN a través de Convenios PAPS II, APS-SA, Bolivia

Esta capa de información geográfica muestra los proyectos cofinanciados por el FONADIN a través de los convenios de financiamiento Programa de Apoyo a la Política Sectorial para implementar la Estrategia Nacional de Desarrollo Integral con Coca (PAPS II) y programa de Apoyo Presupuestario Sectorial de Seguridad Alimentaria (APS-SA). Información referencial de proyectos productivos y con precisión submetrica en caso de proyectos de infraestructura. En el caso de proyectos productivos muestra la localizacion de la comunidades beneficiadas y en el caso de proyectos de infraestructura se levanto las coordenadas a través de sistemas de posicionamiento global (GPS). Información obtenida del FONADIN a diciembre 2020.

## Ficha técnica

- **Capa original:** `geonode:proyectos_fonadin_2020_paps_aps_1_f3e0df3e`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_proyectos_fonadin_2020_paps_aps_1_f3e0df3e`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_proyectos_fonadin_2020_paps_aps_1_f3e0df3e)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 967
- **Extensión WGS84:** `[-67.836661, -18.860643, -64.230844, -15.410977]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_fonadin_2020_paps_aps_1_f3e0df3e/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_proyectos_fonadin_2020_paps_aps_1_f3e0df3e) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_proyectos_fonadin_2020_paps_aps_1_f3e0df3e`).
[^metadata]: Metadatos de geonode:proyectos_fonadin_2020_paps_aps_1_f3e0df3e en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_fonadin_2020_paps_aps_1_f3e0df3e/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_fonadin_2020_paps_aps_1_f3e0df3e/datapackage.json`).
