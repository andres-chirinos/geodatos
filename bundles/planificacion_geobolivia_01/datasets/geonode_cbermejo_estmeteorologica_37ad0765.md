---
type: "Dataset"
title: "Plan Director Cuenca Río Bermejo - Estaciones Meteorológicas, Bolivia"
description: "Información geoespacial de las 82 estaciones meteorológicas de la Cuenca del Río Bermejo que se halla en el departamento de Tarija, datos del Servicio Nacional de Meteorología e Hidrología (SENAMHI), una estación meteorológica es una instalación destinada a medir y registrar regularmente diversas v…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cbermejo_estmeteorologica_37ad0765"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cbermejo_estmeteorologica_37ad0765)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cbermejo_estmeteorologica_37ad0765/metadata.json"
    title: "Metadatos de geonode:cbermejo_estmeteorologica_37ad0765 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cbermejo_estmeteorologica_37ad0765/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Bermejo - Estaciones Meteorológicas, Bolivia"
    alt_label:
      - "geonode:cbermejo_estmeteorologica_37ad0765"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cbermejo_estmeteorologica_37ad0765"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cbermejo_estmeteorologica_37ad0765/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7247
      sha256: "4618a74fd57f3804c5cf74c96f6603785a0c50652c5ada0909d0a6dab45f91be"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cbermejo_estmeteorologica_37ad0765/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 32468
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cbermejo_estmeteorologica_37ad0765/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25305
      sha256: "0be433d51155c26f80bc7f8fbc142f98af407c0679d9f314bbbb44369e842484"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cbermejo_estmeteorologica_37ad0765/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cbermejo_estmeteorologica_37ad0765/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cbermejo_estmeteorologica_37ad0765/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.98, -22.77, -63.87, -21.3]
---

# Plan Director Cuenca Río Bermejo - Estaciones Meteorológicas, Bolivia

Información geoespacial de las 82 estaciones meteorológicas de la Cuenca del Río Bermejo que se halla en el departamento de Tarija, datos del Servicio Nacional de Meteorología e Hidrología (SENAMHI), una estación meteorológica es una instalación destinada a medir y registrar regularmente diversas variables meteorológicas. Estos datos se utilizan tanto para la elaboración de predicciones meteorológicas a partir de modelos numéricos como para estudios climáticos. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2016.

## Ficha técnica

- **Capa original:** `geonode:cbermejo_estmeteorologica_37ad0765`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cbermejo_estmeteorologica_37ad0765`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cbermejo_estmeteorologica_37ad0765)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 82
- **Extensión WGS84:** `[-64.98, -22.77, -63.87, -21.3]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cbermejo_estmeteorologica_37ad0765/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cbermejo_estmeteorologica_37ad0765) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cbermejo_estmeteorologica_37ad0765`).
[^metadata]: Metadatos de geonode:cbermejo_estmeteorologica_37ad0765 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cbermejo_estmeteorologica_37ad0765/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cbermejo_estmeteorologica_37ad0765/datapackage.json`).
