---
type: "Dataset"
title: "Densidad Poblacional por Departamento según Censo 2012, Bolivia"
description: "Información geoespacial de la densidad poblacional por departamento, que se refiere al número medio de sujetos que residen en un kilómetro cuadrado de territorio, en base a los datos del censo 2012 Bolivia registro 9.3 habitantes por Km2, los departamentos con mayor densidad poblacional son: Cochab…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_densidad_poblacional_dpto2012ine_0cd196e3"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_densidad_poblacional_dpto2012ine_0cd196e3)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_poblacional_dpto2012ine_0cd196e3/metadata.json"
    title: "Metadatos de geonode:densidad_poblacional_dpto2012ine_0cd196e3 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_poblacional_dpto2012ine_0cd196e3/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Densidad Poblacional por Departamento según Censo 2012, Bolivia"
    alt_label:
      - "geonode:densidad_poblacional_dpto2012ine_0cd196e3"
      - "geodatosbolivia_planificacion_geobolivia_geonode_densidad_poblacional_dpto2012ine_0cd196e3"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_densidad_poblacional_dpto2012ine_0cd196e3/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1759989
      sha256: "3791704e290afac8ffae3503ef62c9422d6d248d08e0524fa485d44812ccf5ac"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_densidad_poblacional_dpto2012ine_0cd196e3/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4919368
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_densidad_poblacional_dpto2012ine_0cd196e3/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 193206
      sha256: "a223198100dbbf13965e58c8035087efa3ab4dd8fff6bec5858ed2b2c935fb31"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_poblacional_dpto2012ine_0cd196e3/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_poblacional_dpto2012ine_0cd196e3/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_poblacional_dpto2012ine_0cd196e3/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Densidad Poblacional por Departamento según Censo 2012, Bolivia

Información geoespacial de la densidad poblacional por departamento, que se refiere al número medio de sujetos que residen en un kilómetro cuadrado de territorio, en base a los datos del censo 2012 Bolivia registro 9.3 habitantes por Km2, los departamentos con mayor densidad poblacional son: Cochabamba, La Paz, Tarija y Oruro; mientras que Potosí, Santa Cruz, Beni y Pando tienen la menor. Información obtenida del Instituto Nacional de Estadística a junio 2019.

## Ficha técnica

- **Capa original:** `geonode:densidad_poblacional_dpto2012ine_0cd196e3`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_densidad_poblacional_dpto2012ine_0cd196e3`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_densidad_poblacional_dpto2012ine_0cd196e3)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_poblacional_dpto2012ine_0cd196e3/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_densidad_poblacional_dpto2012ine_0cd196e3) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_densidad_poblacional_dpto2012ine_0cd196e3`).
[^metadata]: Metadatos de geonode:densidad_poblacional_dpto2012ine_0cd196e3 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_poblacional_dpto2012ine_0cd196e3/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_poblacional_dpto2012ine_0cd196e3/datapackage.json`).
