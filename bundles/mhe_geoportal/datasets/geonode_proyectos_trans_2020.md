---
type: "Dataset"
title: "Proyectos_Trans_2020"
description: "Capa vectorial geonode:Proyectos_Trans_2020 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_proyectos_trans_2020"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_proyectos_trans_2020)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_proyectos_trans_2020/metadata.json"
    title: "Metadatos de geonode:Proyectos_Trans_2020 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_proyectos_trans_2020/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyectos_Trans_2020"
    alt_label:
      - "geonode:Proyectos_Trans_2020"
      - "geodatosbolivia_mhe_geoportal_geonode_proyectos_trans_2020"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_proyectos_trans_2020/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8205
      sha256: "6d71cf710986f9261c364ba9f445eb287d135f67ca1549fb1aa5f27b5cbdfef7"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_proyectos_trans_2020/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11992
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_proyectos_trans_2020/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27147
      sha256: "42c447c03747fc32d48265d7cd36c8bf6c179ba31163fdf58ff8ffe5c1631974"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_proyectos_trans_2020/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_proyectos_trans_2020/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_proyectos_trans_2020/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.933418, -18.383207, -62.509039, -14.834045]
---

# Proyectos_Trans_2020

Capa vectorial geonode:Proyectos_Trans_2020 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Proyectos_Trans_2020`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_proyectos_trans_2020`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_proyectos_trans_2020)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-67.933418, -18.383207, -62.509039, -14.834045]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_proyectos_trans_2020/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_proyectos_trans_2020) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_proyectos_trans_2020`).
[^metadata]: Metadatos de geonode:Proyectos_Trans_2020 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_proyectos_trans_2020/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_proyectos_trans_2020/datapackage.json`).
