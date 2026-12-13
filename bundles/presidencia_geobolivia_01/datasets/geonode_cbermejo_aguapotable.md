---
type: "Dataset"
title: "Plan Director Cuenca Río Bermejo - Proyectos Agua Potable_ Bolivia"
description: "El mapa muestra los 66 proyectos de agua potable en la Cuenca del Río Bermejo del Departamento de Tarija, los tipos son: Agua, Agua Potable, Saneamiento, Agua y Saneamiento, proyectos concluidos hasta 2016, datos del Viceministerio de Agua Potable y Saneamiento Básico, información obtenida del Vice…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_aguapotable"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_aguapotable)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_aguapotable/metadata.json"
    title: "Metadatos de geonode:cbermejo_aguapotable en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_aguapotable/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Bermejo - Proyectos Agua Potable_ Bolivia"
    alt_label:
      - "geonode:cbermejo_aguapotable"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_aguapotable"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_aguapotable/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10646
      sha256: "2592e7f8e36bb3e5b243ec8068c93b1052a675a591a8570f598291687d467745"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_aguapotable/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 31657
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_aguapotable/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23300
      sha256: "96c6697954551eef1a123f182f5bd9fdfcf080f66a53c2e961713f6c1fd28272"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_aguapotable/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_aguapotable/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_aguapotable/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.99526, -22.732426, -63.845379, -21.349978]
---

# Plan Director Cuenca Río Bermejo - Proyectos Agua Potable_ Bolivia

El mapa muestra los 66 proyectos de agua potable en la Cuenca del Río Bermejo del Departamento de Tarija, los tipos son: Agua, Agua Potable, Saneamiento, Agua y Saneamiento, proyectos concluidos hasta 2016, datos del Viceministerio de Agua Potable y Saneamiento Básico, información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2016.

## Ficha técnica

- **Capa original:** `geonode:cbermejo_aguapotable`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_aguapotable`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_aguapotable)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 66
- **Extensión WGS84:** `[-64.99526, -22.732426, -63.845379, -21.349978]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_aguapotable/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_aguapotable) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_aguapotable`).
[^metadata]: Metadatos de geonode:cbermejo_aguapotable en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_aguapotable/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_aguapotable/datapackage.json`).
