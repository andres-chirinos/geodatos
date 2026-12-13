---
type: "Dataset"
title: "Plan Director Cuenca Río Bermejo - Proyectos Agua Potable, Bolivia"
description: "Información geoespacial de los 66 proyectos de agua potable en la Cuenca del Río Bermejo del Departamento de Tarija, los tipos son: Agua, Agua Potable, Saneamiento, Agua y Saneamiento, proyectos concluidos hasta 2016, datos del Viceministerio de Agua Potable y Saneamiento Básico, información obteni…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cbermejo_aguapotable_b7096020"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cbermejo_aguapotable_b7096020)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cbermejo_aguapotable_b7096020/metadata.json"
    title: "Metadatos de geonode:cbermejo_aguapotable_b7096020 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cbermejo_aguapotable_b7096020/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Bermejo - Proyectos Agua Potable, Bolivia"
    alt_label:
      - "geonode:cbermejo_aguapotable_b7096020"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cbermejo_aguapotable_b7096020"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cbermejo_aguapotable_b7096020/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10660
      sha256: "cc71b53677018e1624235a7b24101bb9f37d8f03dafa2e06092e51701066ac36"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cbermejo_aguapotable_b7096020/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 32572
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cbermejo_aguapotable_b7096020/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23300
      sha256: "96c6697954551eef1a123f182f5bd9fdfcf080f66a53c2e961713f6c1fd28272"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cbermejo_aguapotable_b7096020/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cbermejo_aguapotable_b7096020/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cbermejo_aguapotable_b7096020/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.99526, -22.732426, -63.845379, -21.349978]
---

# Plan Director Cuenca Río Bermejo - Proyectos Agua Potable, Bolivia

Información geoespacial de los 66 proyectos de agua potable en la Cuenca del Río Bermejo del Departamento de Tarija, los tipos son: Agua, Agua Potable, Saneamiento, Agua y Saneamiento, proyectos concluidos hasta 2016, datos del Viceministerio de Agua Potable y Saneamiento Básico, información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2016.

## Ficha técnica

- **Capa original:** `geonode:cbermejo_aguapotable_b7096020`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cbermejo_aguapotable_b7096020`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cbermejo_aguapotable_b7096020)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 66
- **Extensión WGS84:** `[-64.99526, -22.732426, -63.845379, -21.349978]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cbermejo_aguapotable_b7096020/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cbermejo_aguapotable_b7096020) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cbermejo_aguapotable_b7096020`).
[^metadata]: Metadatos de geonode:cbermejo_aguapotable_b7096020 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cbermejo_aguapotable_b7096020/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cbermejo_aguapotable_b7096020/datapackage.json`).
