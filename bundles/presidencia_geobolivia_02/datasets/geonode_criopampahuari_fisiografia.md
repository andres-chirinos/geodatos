---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari - Fisiografía_ Bolivia"
description: "El mapa muestra las unidades fisiográficas en la cuenca Pampa Huari como ser: Planicies, Llanuras de Piedemonte, Colinas Altas, Serranías Medias, Montañas Altas, Medias y Bajas, información obtenida del Viceministerio de Recursos Hídricos y Riego a febrero 2019."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_fisiografia"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_fisiografia)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_fisiografia/metadata.json"
    title: "Metadatos de geonode:criopampahuari_fisiografia en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_fisiografia/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari - Fisiografía_ Bolivia"
    alt_label:
      - "geonode:criopampahuari_fisiografia"
      - "geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_fisiografia"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_fisiografia/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3268961
      sha256: "504ca1f230bddc32492483928270ecceb8715b82c52c6bd3110c056f6bbd8c04"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_fisiografia/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6884496
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_fisiografia/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 468324
      sha256: "e5e609e7751cd83b6c4fb131118219c971cc380f752b277a13982d873e361e05"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_fisiografia/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_fisiografia/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_fisiografia/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.187786, -19.73484, -65.639049, -19.294293]
---

# Plan Director Cuenca Río Pampa Huari - Fisiografía_ Bolivia

El mapa muestra las unidades fisiográficas en la cuenca Pampa Huari como ser: Planicies, Llanuras de Piedemonte, Colinas Altas, Serranías Medias, Montañas Altas, Medias y Bajas, información obtenida del Viceministerio de Recursos Hídricos y Riego a febrero 2019.

## Ficha técnica

- **Capa original:** `geonode:criopampahuari_fisiografia`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_fisiografia`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_fisiografia)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-66.187786, -19.73484, -65.639049, -19.294293]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_fisiografia/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_fisiografia) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_fisiografia`).
[^metadata]: Metadatos de geonode:criopampahuari_fisiografia en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_fisiografia/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_fisiografia/datapackage.json`).
