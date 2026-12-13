---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari - Represas, Bolivia"
description: "Información geoespacial de las 23 represas que se encuentran en la cuenca río Pampa Huari, los usos son: Agua Potable, Minería y Riego. Información obtenida del Viceministerio de Recursos Hídricos y Riego a febrero del 2019."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_represas_eb59d038"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_represas_eb59d038)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_represas_eb59d038/metadata.json"
    title: "Metadatos de geonode:criopampahuari_represas_eb59d038 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_represas_eb59d038/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari - Represas, Bolivia"
    alt_label:
      - "geonode:criopampahuari_represas_eb59d038"
      - "geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_represas_eb59d038"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_represas_eb59d038/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6910
      sha256: "e107b23311ace4ec89f688e0764a8c3eeb1606be4f3099c00aa9b03fa5047887"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_represas_eb59d038/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12118
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_represas_eb59d038/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24765
      sha256: "ac133f0b22f540c6d3b295170c2276c2f480f52d90e0628658146766e99cfdc1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_represas_eb59d038/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_represas_eb59d038/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_represas_eb59d038/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.9592, -19.6606, -65.6861, -19.422711]
---

# Plan Director Cuenca Río Pampa Huari - Represas, Bolivia

Información geoespacial de las 23 represas que se encuentran en la cuenca río Pampa Huari, los usos son: Agua Potable, Minería y Riego. Información obtenida del Viceministerio de Recursos Hídricos y Riego a febrero del 2019.

## Ficha técnica

- **Capa original:** `geonode:criopampahuari_represas_eb59d038`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_represas_eb59d038`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_represas_eb59d038)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 23
- **Extensión WGS84:** `[-65.9592, -19.6606, -65.6861, -19.422711]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_represas_eb59d038/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_represas_eb59d038) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_represas_eb59d038`).
[^metadata]: Metadatos de geonode:criopampahuari_represas_eb59d038 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_represas_eb59d038/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_represas_eb59d038/datapackage.json`).
