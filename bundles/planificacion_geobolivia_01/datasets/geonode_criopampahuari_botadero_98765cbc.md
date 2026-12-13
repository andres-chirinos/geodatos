---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari – Botaderos y Rellenos Sanitarios, Bolivia"
description: "Información geoespacial de la ubicación de botaderos y rellenos sanitarios en la cuenca del río pampa Huari, información del Viceministerio de Recursos Hídricos y Riego a fecha febrero 2019."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_botadero_98765cbc"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_botadero_98765cbc)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_botadero_98765cbc/metadata.json"
    title: "Metadatos de geonode:criopampahuari_botadero_98765cbc en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_botadero_98765cbc/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari – Botaderos y Rellenos Sanitarios, Bolivia"
    alt_label:
      - "geonode:criopampahuari_botadero_98765cbc"
      - "geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_botadero_98765cbc"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_botadero_98765cbc/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3490
      sha256: "6f18f6fe7d4fd058a6171d62bb7ce114fbcc00591c67b70e9e92f706c8314ff3"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_botadero_98765cbc/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2760
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_botadero_98765cbc/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18291
      sha256: "20d80dcebcfe08ff5f624d91afc689852d92c47bce3603857ea8844d1f26e033"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_botadero_98765cbc/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_botadero_98765cbc/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_botadero_98765cbc/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.810451, -19.55625, -65.732095, -19.455842]
---

# Plan Director Cuenca Río Pampa Huari – Botaderos y Rellenos Sanitarios, Bolivia

Información geoespacial de la ubicación de botaderos y rellenos sanitarios en la cuenca del río pampa Huari, información del Viceministerio de Recursos Hídricos y Riego a fecha febrero 2019.

## Ficha técnica

- **Capa original:** `geonode:criopampahuari_botadero_98765cbc`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_botadero_98765cbc`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_botadero_98765cbc)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-65.810451, -19.55625, -65.732095, -19.455842]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_botadero_98765cbc/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_botadero_98765cbc) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_botadero_98765cbc`).
[^metadata]: Metadatos de geonode:criopampahuari_botadero_98765cbc en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_botadero_98765cbc/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_botadero_98765cbc/datapackage.json`).
