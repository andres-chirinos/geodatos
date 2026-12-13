---
type: "Dataset"
title: "Plan Director Cuenca Río Cotagaita - Erosión, Bolivia"
description: "Muestra la información relevante de zonas bajo riesgo en la cuenca, en el marco del Plan Director de la Cuenca del Río Cotagaita. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha febrero del 2019."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criocotagaita_erosion_b6ac5701"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criocotagaita_erosion_b6ac5701)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criocotagaita_erosion_b6ac5701/metadata.json"
    title: "Metadatos de geonode:criocotagaita_erosion_b6ac5701 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criocotagaita_erosion_b6ac5701/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Cotagaita - Erosión, Bolivia"
    alt_label:
      - "geonode:criocotagaita_erosion_b6ac5701"
      - "geodatosbolivia_planificacion_geobolivia_geonode_criocotagaita_erosion_b6ac5701"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criocotagaita_erosion_b6ac5701/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 368794
      sha256: "b34072658458891dd2dddc9f9077f308a407d3706acfd94f67f0ee16ca347618"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criocotagaita_erosion_b6ac5701/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 870189
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criocotagaita_erosion_b6ac5701/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 166900
      sha256: "917d44e5cfbcfed41e22ba8172068792deedeae447eb62dbd7ad51b5afb9798b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criocotagaita_erosion_b6ac5701/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criocotagaita_erosion_b6ac5701/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criocotagaita_erosion_b6ac5701/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.370477, -21.375014, -65.415501, -20.294419]
---

# Plan Director Cuenca Río Cotagaita - Erosión, Bolivia

Muestra la información relevante de zonas bajo riesgo en la cuenca, en el marco del Plan Director de la Cuenca del Río Cotagaita. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha febrero del 2019.

## Ficha técnica

- **Capa original:** `geonode:criocotagaita_erosion_b6ac5701`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_criocotagaita_erosion_b6ac5701`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criocotagaita_erosion_b6ac5701)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 55
- **Extensión WGS84:** `[-66.370477, -21.375014, -65.415501, -20.294419]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criocotagaita_erosion_b6ac5701/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criocotagaita_erosion_b6ac5701) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criocotagaita_erosion_b6ac5701`).
[^metadata]: Metadatos de geonode:criocotagaita_erosion_b6ac5701 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criocotagaita_erosion_b6ac5701/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criocotagaita_erosion_b6ac5701/datapackage.json`).
