---
type: "Dataset"
title: "gen_sin_20220808"
description: "Capa vectorial geonode:gen_sin_20220808 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_gen_sin_20220808"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_gen_sin_20220808)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_sin_20220808/metadata.json"
    title: "Metadatos de geonode:gen_sin_20220808 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_sin_20220808/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "gen_sin_20220808"
    alt_label:
      - "geonode:gen_sin_20220808"
      - "geodatosbolivia_mhe_geoportal_geonode_gen_sin_20220808"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_gen_sin_20220808/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6723
      sha256: "ac27a4412f0c3f4c7345b83359be85877fd2932109ca1524b34ac2f3436a4d4a"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_gen_sin_20220808/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 17208
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_gen_sin_20220808/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26170
      sha256: "7167928e0e152d1845f985baa4a7ac9db8f475b6d6a1a5651549bac681a935f5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_sin_20220808/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_sin_20220808/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_sin_20220808/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.181144, -21.835192, -62.838045, -13.747522]
---

# gen_sin_20220808

Capa vectorial geonode:gen_sin_20220808 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:gen_sin_20220808`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_gen_sin_20220808`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_gen_sin_20220808)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 55
- **Extensión WGS84:** `[-68.181144, -21.835192, -62.838045, -13.747522]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_sin_20220808/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_gen_sin_20220808) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_gen_sin_20220808`).
[^metadata]: Metadatos de geonode:gen_sin_20220808 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_sin_20220808/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_sin_20220808/datapackage.json`).
