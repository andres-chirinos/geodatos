---
type: "Dataset"
title: "MT_Minired"
description: "Capa vectorial geonode:MT_Minired de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_mt_minired"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_mt_minired)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mt_minired/metadata.json"
    title: "Metadatos de geonode:MT_Minired en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mt_minired/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "MT_Minired"
    alt_label:
      - "geonode:MT_Minired"
      - "geodatosbolivia_mhe_geoportal_geonode_mt_minired"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_mt_minired/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6618
      sha256: "90c386804ce43596c935cd3db59de1d4b19ebe043b104a7d55979a3e07e895bd"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_mt_minired/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11360
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_mt_minired/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20779
      sha256: "12ff5777991de962c351c7078c52b9631ec784e0ea07f48eca30439c09b56e5d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mt_minired/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mt_minired/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mt_minired/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.473052, -17.483051, -60.565833, -10.330324]
---

# MT_Minired

Capa vectorial geonode:MT_Minired de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:MT_Minired`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_mt_minired`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_mt_minired)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 18
- **Extensión WGS84:** `[-66.473052, -17.483051, -60.565833, -10.330324]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mt_minired/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_mt_minired) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_mt_minired`).
[^metadata]: Metadatos de geonode:MT_Minired en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mt_minired/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mt_minired/datapackage.json`).
