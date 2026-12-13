---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari – Alcantarillado Cuidad de Potosí_ Bolivia"
description: "El mapa muestra el acceso a la red de alcantarillado de la ciudad de Potosí en la Cuenca del Río Pampa Huari. Información obtenida del Viceministerio de Recursos Hídricos y Riego a febrero del 2019."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_alcantarillado"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_alcantarillado)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_alcantarillado/metadata.json"
    title: "Metadatos de geonode:criopampahuari_alcantarillado en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_alcantarillado/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari – Alcantarillado Cuidad de Potosí_ Bolivia"
    alt_label:
      - "geonode:criopampahuari_alcantarillado"
      - "geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_alcantarillado"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_alcantarillado/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 121716
      sha256: "eb7a28d5f139e98a36012f60f11927ce005c24380d95d87a0c5b7500629b4512"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_alcantarillado/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 382681
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_alcantarillado/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 90418
      sha256: "9382acc0c5ebcdc54799e3d4d757ef4f4ed792bf906d1d8ae0f984c7554bb285"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_alcantarillado/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_alcantarillado/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_alcantarillado/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.787458, -19.609065, -65.728009, -19.552563]
---

# Plan Director Cuenca Río Pampa Huari – Alcantarillado Cuidad de Potosí_ Bolivia

El mapa muestra el acceso a la red de alcantarillado de la ciudad de Potosí en la Cuenca del Río Pampa Huari. Información obtenida del Viceministerio de Recursos Hídricos y Riego a febrero del 2019.

## Ficha técnica

- **Capa original:** `geonode:criopampahuari_alcantarillado`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_alcantarillado`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_alcantarillado)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 828
- **Extensión WGS84:** `[-65.787458, -19.609065, -65.728009, -19.552563]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_alcantarillado/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_alcantarillado) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_alcantarillado`).
[^metadata]: Metadatos de geonode:criopampahuari_alcantarillado en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_alcantarillado/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_alcantarillado/datapackage.json`).
