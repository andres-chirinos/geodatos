---
type: "Dataset"
title: "SistemaOcuri"
description: "Capa vectorial geonode:SistemaOcuri de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mhe_geoportal"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_sistemaocuri"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_sistemaocuri)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistemaocuri/metadata.json"
    title: "Metadatos de geonode:SistemaOcuri en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistemaocuri/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "SistemaOcuri"
    alt_label:
      - "geonode:SistemaOcuri"
      - "geodatosbolivia_mhe_geoportal_geonode_sistemaocuri"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_sistemaocuri/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 550738
      sha256: "406c707eb8c9c8ccd191d9f84792cbbe837fa26ee9086ff2edbbc642a98ce452"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_sistemaocuri/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3796683
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_sistemaocuri/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 566716
      sha256: "356eb584c3285dc2696e93f7b5600706fa9d7ea82a2ddf4a951af1ca8bbd2dbc"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mhe_geoportal.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistemaocuri/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistemaocuri/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistemaocuri/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.36275, -19.07714, -65.367793, -18.49365]
---

# SistemaOcuri

Capa vectorial geonode:SistemaOcuri de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:SistemaOcuri`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_sistemaocuri`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_sistemaocuri)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14653
- **Extensión WGS84:** `[-66.36275, -19.07714, -65.367793, -18.49365]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistemaocuri/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_sistemaocuri) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_sistemaocuri`).
[^metadata]: Metadatos de geonode:SistemaOcuri en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistemaocuri/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistemaocuri/datapackage.json`).
