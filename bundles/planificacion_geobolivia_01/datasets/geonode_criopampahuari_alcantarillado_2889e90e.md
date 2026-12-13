---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari – Alcantarillado Cuidad de Potosí, Bolivia"
description: "Información geoespacial del acceso a la red de alcantarillado de la ciudad de Potosí en la Cuenca del Río Pampa Huari. Información obtenida del Viceministerio de Recursos Hídricos y Riego a febrero del 2019."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_alcantarillado_2889e90e"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_alcantarillado_2889e90e)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_alcantarillado_2889e90e/metadata.json"
    title: "Metadatos de geonode:criopampahuari_alcantarillado_2889e90e en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_alcantarillado_2889e90e/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari – Alcantarillado Cuidad de Potosí, Bolivia"
    alt_label:
      - "geonode:criopampahuari_alcantarillado_2889e90e"
      - "geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_alcantarillado_2889e90e"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_alcantarillado_2889e90e/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 99199
      sha256: "007bc6d7b51d530059e76dfbd319a64e5e59a4f7282d61297038ee52af7a8ac8"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_alcantarillado_2889e90e/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 394993
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_alcantarillado_2889e90e/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 90418
      sha256: "9382acc0c5ebcdc54799e3d4d757ef4f4ed792bf906d1d8ae0f984c7554bb285"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_alcantarillado_2889e90e/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_alcantarillado_2889e90e/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_alcantarillado_2889e90e/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.787458, -19.609065, -65.728009, -19.552563]
---

# Plan Director Cuenca Río Pampa Huari – Alcantarillado Cuidad de Potosí, Bolivia

Información geoespacial del acceso a la red de alcantarillado de la ciudad de Potosí en la Cuenca del Río Pampa Huari. Información obtenida del Viceministerio de Recursos Hídricos y Riego a febrero del 2019.

## Ficha técnica

- **Capa original:** `geonode:criopampahuari_alcantarillado_2889e90e`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_alcantarillado_2889e90e`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_alcantarillado_2889e90e)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 828
- **Extensión WGS84:** `[-65.787458, -19.609065, -65.728009, -19.552563]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_alcantarillado_2889e90e/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_alcantarillado_2889e90e) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_alcantarillado_2889e90e`).
[^metadata]: Metadatos de geonode:criopampahuari_alcantarillado_2889e90e en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_alcantarillado_2889e90e/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_alcantarillado_2889e90e/datapackage.json`).
