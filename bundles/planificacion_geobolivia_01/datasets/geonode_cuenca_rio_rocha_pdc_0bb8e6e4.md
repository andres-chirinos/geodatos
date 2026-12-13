---
type: "Dataset"
title: "Plan Director Cuenca Río Rocha - Límite de Cuenca, Bolivia (2018)"
description: "Información geoespacial de la Cuenca del Río Rocha ha escala 1:250.000, que se encuentra ubicada en el Departamento de Cochabamba, con un superficie de 3.655 Km2, que se inicia en el cordillera del Tunari y otras partes altas como Tiraque, hasta la confluencia con el Río Arque, sin embargo el área…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cuenca_rio_rocha_pdc_0bb8e6e4"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cuenca_rio_rocha_pdc_0bb8e6e4)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuenca_rio_rocha_pdc_0bb8e6e4/metadata.json"
    title: "Metadatos de geonode:cuenca_rio_rocha_pdc_0bb8e6e4 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuenca_rio_rocha_pdc_0bb8e6e4/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Rocha - Límite de Cuenca, Bolivia (2018)"
    alt_label:
      - "geonode:cuenca_rio_rocha_pdc_0bb8e6e4"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cuenca_rio_rocha_pdc_0bb8e6e4"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cuenca_rio_rocha_pdc_0bb8e6e4/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 122795
      sha256: "2a766cb5b9bd14589c02684f74974fcacb7279bdb3242c00ba60f397ee965ef8"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cuenca_rio_rocha_pdc_0bb8e6e4/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 325329
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cuenca_rio_rocha_pdc_0bb8e6e4/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 43211
      sha256: "c3fab621592e5ab590cd09cc058c591dca34d4b849b3269573ca6ce4cf62454b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuenca_rio_rocha_pdc_0bb8e6e4/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuenca_rio_rocha_pdc_0bb8e6e4/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuenca_rio_rocha_pdc_0bb8e6e4/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.536191, -17.870027, -65.574648, -17.231247]
---

# Plan Director Cuenca Río Rocha - Límite de Cuenca, Bolivia (2018)

Información geoespacial de la Cuenca del Río Rocha ha escala 1:250.000, que se encuentra ubicada en el Departamento de Cochabamba, con un superficie de 3.655 Km2, que se inicia en el cordillera del Tunari y otras partes altas como Tiraque, hasta la confluencia con el Río Arque, sin embargo el área de estudio del Plan Director de la Cuenca del Río Rocha considera como punto de salida de la cuenca, la confluencia con el río Tapacarí. Abarca diez de las dieciséis provincias y veinticuatro de los cuarenta y siete municipios, de acuerdo con el censo del año 2012 el 74.56% (1.310.908 habitantes) del total de la población del Departamento de Cochabamba, habita en torno a ella. En esta cuenca se halla la ciudad de Cochabamba. Información proporcionada por el Viceministerio de Recursos Hídricos y Riego, ha marzo del 2018.

## Ficha técnica

- **Capa original:** `geonode:cuenca_rio_rocha_pdc_0bb8e6e4`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cuenca_rio_rocha_pdc_0bb8e6e4`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cuenca_rio_rocha_pdc_0bb8e6e4)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-66.536191, -17.870027, -65.574648, -17.231247]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuenca_rio_rocha_pdc_0bb8e6e4/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cuenca_rio_rocha_pdc_0bb8e6e4) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cuenca_rio_rocha_pdc_0bb8e6e4`).
[^metadata]: Metadatos de geonode:cuenca_rio_rocha_pdc_0bb8e6e4 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuenca_rio_rocha_pdc_0bb8e6e4/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuenca_rio_rocha_pdc_0bb8e6e4/datapackage.json`).
