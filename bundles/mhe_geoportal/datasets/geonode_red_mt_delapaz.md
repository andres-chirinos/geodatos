---
type: "Dataset"
title: "Red_MT_DELAPAZ"
description: "Capa vectorial geonode:Red_MT_DELAPAZ de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_red_mt_delapaz"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_red_mt_delapaz)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_red_mt_delapaz/metadata.json"
    title: "Metadatos de geonode:Red_MT_DELAPAZ en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_red_mt_delapaz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red_MT_DELAPAZ"
    alt_label:
      - "geonode:Red_MT_DELAPAZ"
      - "geodatosbolivia_mhe_geoportal_geonode_red_mt_delapaz"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_red_mt_delapaz/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7510218
      sha256: "7fa903f9a3b9f6319f4b61985042dca0a402162817a9398564adadac39b9f5b9"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_red_mt_delapaz/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 43212124
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_red_mt_delapaz/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2696677
      sha256: "f2c4bbdcb95e3c09b6ab073f313d05c19ce2d608a46495dbd3b78c371a75fad2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_red_mt_delapaz/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_red_mt_delapaz/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_red_mt_delapaz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.593128, -17.866763, -66.78758, -13.751587]
---

# Red_MT_DELAPAZ

Capa vectorial geonode:Red_MT_DELAPAZ de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Red_MT_DELAPAZ`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_red_mt_delapaz`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_red_mt_delapaz)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 150670
- **Extensión WGS84:** `[-69.593128, -17.866763, -66.78758, -13.751587]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_red_mt_delapaz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_red_mt_delapaz) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_red_mt_delapaz`).
[^metadata]: Metadatos de geonode:Red_MT_DELAPAZ en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_red_mt_delapaz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_red_mt_delapaz/datapackage.json`).
