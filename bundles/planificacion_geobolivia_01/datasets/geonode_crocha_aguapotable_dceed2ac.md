---
type: "Dataset"
title: "Plan Director Cuenca Río Rocha - Proyectos Agua Potable, Bolivia"
description: "Información geoespacial de los 139 proyectos de agua potable en la Cuenca del Río Rocha del Departamento de Cochabamba, los tipos son: Agua, Agua Potable, Drenaje, Saneamiento, Agua y Saneamiento, proyectos concluidos hasta 2016, datos del Viceministerio de Agua Potable y Saneamiento Básico, inform…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_crocha_aguapotable_dceed2ac"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_crocha_aguapotable_dceed2ac)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_aguapotable_dceed2ac/metadata.json"
    title: "Metadatos de geonode:crocha_aguapotable_dceed2ac en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_aguapotable_dceed2ac/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Rocha - Proyectos Agua Potable, Bolivia"
    alt_label:
      - "geonode:crocha_aguapotable_dceed2ac"
      - "geodatosbolivia_planificacion_geobolivia_geonode_crocha_aguapotable_dceed2ac"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_crocha_aguapotable_dceed2ac/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16253
      sha256: "2d7e8f570f1068a9397d82ec808aa9bdbf27f275226811cc906793fc932022da"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_crocha_aguapotable_dceed2ac/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 78999
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_crocha_aguapotable_dceed2ac/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 31794
      sha256: "0841645acd600ace083a715520086ab8681eec6166feed6c4b8ebb55afa13d3d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_aguapotable_dceed2ac/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_aguapotable_dceed2ac/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_aguapotable_dceed2ac/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.383816, -17.833765, -65.681838, -17.285275]
---

# Plan Director Cuenca Río Rocha - Proyectos Agua Potable, Bolivia

Información geoespacial de los 139 proyectos de agua potable en la Cuenca del Río Rocha del Departamento de Cochabamba, los tipos son: Agua, Agua Potable, Drenaje, Saneamiento, Agua y Saneamiento, proyectos concluidos hasta 2016, datos del Viceministerio de Agua Potable y Saneamiento Básico, información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2016.

## Ficha técnica

- **Capa original:** `geonode:crocha_aguapotable_dceed2ac`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_crocha_aguapotable_dceed2ac`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_crocha_aguapotable_dceed2ac)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 139
- **Extensión WGS84:** `[-66.383816, -17.833765, -65.681838, -17.285275]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_aguapotable_dceed2ac/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_crocha_aguapotable_dceed2ac) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_crocha_aguapotable_dceed2ac`).
[^metadata]: Metadatos de geonode:crocha_aguapotable_dceed2ac en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_aguapotable_dceed2ac/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_aguapotable_dceed2ac/datapackage.json`).
