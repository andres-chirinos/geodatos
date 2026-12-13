---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari - Represas_ Bolivia"
description: "El mapa muestra la ubicación espacial de las 23 represas que se encuentran en la cuenca río Pampa Huari, los usos son: Agua Potable, Minería y Riego. Información obtenida del Viceministerio de Recursos Hídricos y Riego a febrero del 2019."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_represas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_represas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_represas/metadata.json"
    title: "Metadatos de geonode:criopampahuari_represas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_represas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari - Represas_ Bolivia"
    alt_label:
      - "geonode:criopampahuari_represas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_represas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_represas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6858
      sha256: "65d67d631de893932ccafbf12d0526d45cba1bdfd1bcd3f77d041a0986324c40"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_represas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11805
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_represas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24765
      sha256: "ac133f0b22f540c6d3b295170c2276c2f480f52d90e0628658146766e99cfdc1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_represas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_represas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_represas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.9592, -19.6606, -65.6861, -19.422711]
---

# Plan Director Cuenca Río Pampa Huari - Represas_ Bolivia

El mapa muestra la ubicación espacial de las 23 represas que se encuentran en la cuenca río Pampa Huari, los usos son: Agua Potable, Minería y Riego. Información obtenida del Viceministerio de Recursos Hídricos y Riego a febrero del 2019.

## Ficha técnica

- **Capa original:** `geonode:criopampahuari_represas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_represas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_represas)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 23
- **Extensión WGS84:** `[-65.9592, -19.6606, -65.6861, -19.422711]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_represas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_represas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_represas`).
[^metadata]: Metadatos de geonode:criopampahuari_represas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_represas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_represas/datapackage.json`).
