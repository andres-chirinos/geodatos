---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari – Botaderos y Rellenos Sanitarios_ Bolivia"
description: "El mapa muestra la ubicación de botaderos y rellenos sanitarios en la cuenca del río pampa Huari, información del Viceministerio de Recursos Hídricos y Riego a fecha febrero 2019."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_botadero"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_botadero)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_botadero/metadata.json"
    title: "Metadatos de geonode:criopampahuari_botadero en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_botadero/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari – Botaderos y Rellenos Sanitarios_ Bolivia"
    alt_label:
      - "geonode:criopampahuari_botadero"
      - "geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_botadero"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_botadero/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3575
      sha256: "7434314f715e65209859c8b0775760fa34f36fd6b8e34902f84756568afa16ee"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_botadero/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2708
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_botadero/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18291
      sha256: "20d80dcebcfe08ff5f624d91afc689852d92c47bce3603857ea8844d1f26e033"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_botadero/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_botadero/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_botadero/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.810451, -19.55625, -65.732095, -19.455842]
---

# Plan Director Cuenca Río Pampa Huari – Botaderos y Rellenos Sanitarios_ Bolivia

El mapa muestra la ubicación de botaderos y rellenos sanitarios en la cuenca del río pampa Huari, información del Viceministerio de Recursos Hídricos y Riego a fecha febrero 2019.

## Ficha técnica

- **Capa original:** `geonode:criopampahuari_botadero`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_botadero`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_botadero)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-65.810451, -19.55625, -65.732095, -19.455842]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_botadero/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_botadero) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_botadero`).
[^metadata]: Metadatos de geonode:criopampahuari_botadero en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_botadero/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_botadero/datapackage.json`).
