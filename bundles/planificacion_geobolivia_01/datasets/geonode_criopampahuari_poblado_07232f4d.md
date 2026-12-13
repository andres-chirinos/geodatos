---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari - Centros Poblados 2012, Bolivia"
description: "Información geoespacial de la localización de los centros poblados existentes en la cuenca del río pampa Huari según CNPV 2012 y ajustado con trabajo de campo 2018. Información obtenida del Viceministerio de Recursos Hídricos y Riego a febrero del 2019."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_poblado_07232f4d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_poblado_07232f4d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_poblado_07232f4d/metadata.json"
    title: "Metadatos de geonode:criopampahuari_poblado_07232f4d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_poblado_07232f4d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari - Centros Poblados 2012, Bolivia"
    alt_label:
      - "geonode:criopampahuari_poblado_07232f4d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_poblado_07232f4d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_poblado_07232f4d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6638
      sha256: "679e383c5d8cccb7265d0dad351e58034a64f06ac715265f7e50ebb12d6ab8f3"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_poblado_07232f4d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16966
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_poblado_07232f4d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23928
      sha256: "93b40f0ba382ec672a6da90ad9cf786e2b57c454cec79f3762e599eb4403eb8c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_poblado_07232f4d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_poblado_07232f4d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_poblado_07232f4d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.961406, -19.674361, -65.666131, -19.30053]
---

# Plan Director Cuenca Río Pampa Huari - Centros Poblados 2012, Bolivia

Información geoespacial de la localización de los centros poblados existentes en la cuenca del río pampa Huari según CNPV 2012 y ajustado con trabajo de campo 2018. Información obtenida del Viceministerio de Recursos Hídricos y Riego a febrero del 2019.

## Ficha técnica

- **Capa original:** `geonode:criopampahuari_poblado_07232f4d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_poblado_07232f4d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_poblado_07232f4d)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 50
- **Extensión WGS84:** `[-65.961406, -19.674361, -65.666131, -19.30053]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_poblado_07232f4d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_poblado_07232f4d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_poblado_07232f4d`).
[^metadata]: Metadatos de geonode:criopampahuari_poblado_07232f4d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_poblado_07232f4d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_poblado_07232f4d/datapackage.json`).
