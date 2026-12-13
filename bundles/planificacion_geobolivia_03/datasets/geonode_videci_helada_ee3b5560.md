---
type: "Dataset"
title: "RECURRENCIA HISTÓRICA DE HELADAS A NIVEL COMUNIDADES 2002-2023"
description: "El presente producto fue elaborado en la Infraestructura de datos espaciales del Sistema Integrado de Información y Alerta Para la Gestión del Riesgo de Desastres – SINAGERSAT. Esta cobertura muestra la recurrencia histórica con datos del Observatorio Nacional de Desastres a nivel de Comunidades."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_videci_helada_ee3b5560"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_videci_helada_ee3b5560)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_videci_helada_ee3b5560/metadata.json"
    title: "Metadatos de geonode:videci_helada_ee3b5560 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_videci_helada_ee3b5560/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "RECURRENCIA HISTÓRICA DE HELADAS A NIVEL COMUNIDADES 2002-2023"
    alt_label:
      - "geonode:videci_helada_ee3b5560"
      - "geodatosbolivia_planificacion_geobolivia_geonode_videci_helada_ee3b5560"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_videci_helada_ee3b5560/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 246401
      sha256: "640253f63a0ca7dcee17a71d84693b2085f285b71de29df6ec3218484f95ebfa"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_videci_helada_ee3b5560/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 840443
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_videci_helada_ee3b5560/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 160910
      sha256: "d0581012add42a2d962f2107933ca91219bad653ddf4f8b0194441101615d0f2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_videci_helada_ee3b5560/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_videci_helada_ee3b5560/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_videci_helada_ee3b5560/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.63722, -22.88463, -57.53139, -9.645199]
---

# RECURRENCIA HISTÓRICA DE HELADAS A NIVEL COMUNIDADES 2002-2023

El presente producto fue elaborado en la Infraestructura de datos espaciales del Sistema Integrado de Información y Alerta Para la Gestión del Riesgo de Desastres – SINAGERSAT. Esta cobertura muestra la recurrencia histórica con datos del Observatorio Nacional de Desastres a nivel de Comunidades.

## Ficha técnica

- **Capa original:** `geonode:videci_helada_ee3b5560`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_videci_helada_ee3b5560`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_videci_helada_ee3b5560)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 253
- **Extensión WGS84:** `[-69.63722, -22.88463, -57.53139, -9.645199]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_videci_helada_ee3b5560/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_videci_helada_ee3b5560) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_videci_helada_ee3b5560`).
[^metadata]: Metadatos de geonode:videci_helada_ee3b5560 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_videci_helada_ee3b5560/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_videci_helada_ee3b5560/datapackage.json`).
