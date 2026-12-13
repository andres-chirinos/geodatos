---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari - Contaminación Minera_ Bolivia"
description: "Muestra las áreas con contaminación ambiental por actividades mineras en la cuenca del río Pampa Huari, como ser: Deposito minero, Desmontes, Dique de Colas, Pasivo ambiental, etc., información obtenida del Viceministerio de Recursos Hídricos y Riego, ha febrero del 2019"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_contaminacionminera"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_contaminacionminera)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_contaminacionminera/metadata.json"
    title: "Metadatos de geonode:criopampahuari_contaminacionminera en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_contaminacionminera/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari - Contaminación Minera_ Bolivia"
    alt_label:
      - "geonode:criopampahuari_contaminacionminera"
      - "geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_contaminacionminera"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_contaminacionminera/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16094
      sha256: "3fec72b26f25ad39ca2a2798e9644a5dc782b7b7f061ad66cae9b88c20796def"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_contaminacionminera/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 29174
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_contaminacionminera/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28068
      sha256: "6e22b2d0d90d536814eab3193f7174575c32af5468e6940f1b4f12eb19d04114"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_contaminacionminera/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_contaminacionminera/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_contaminacionminera/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.895663, -19.66841, -65.719818, -19.490125]
---

# Plan Director Cuenca Río Pampa Huari - Contaminación Minera_ Bolivia

Muestra las áreas con contaminación ambiental por actividades mineras en la cuenca del río Pampa Huari, como ser: Deposito minero, Desmontes, Dique de Colas, Pasivo ambiental, etc., información obtenida del Viceministerio de Recursos Hídricos y Riego, ha febrero del 2019

## Ficha técnica

- **Capa original:** `geonode:criopampahuari_contaminacionminera`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_contaminacionminera`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_contaminacionminera)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-65.895663, -19.66841, -65.719818, -19.490125]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_contaminacionminera/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_contaminacionminera) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_contaminacionminera`).
[^metadata]: Metadatos de geonode:criopampahuari_contaminacionminera en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_contaminacionminera/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_contaminacionminera/datapackage.json`).
