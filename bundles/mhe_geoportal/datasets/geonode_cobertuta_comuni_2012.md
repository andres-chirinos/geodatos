---
type: "Dataset"
title: "Cobertuta_Comuni_2012"
description: "Capa vectorial geonode:Cobertuta_Comuni_2012 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_cobertuta_comuni_2012"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_cobertuta_comuni_2012)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_cobertuta_comuni_2012/metadata.json"
    title: "Metadatos de geonode:Cobertuta_Comuni_2012 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_cobertuta_comuni_2012/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cobertuta_Comuni_2012"
    alt_label:
      - "geonode:Cobertuta_Comuni_2012"
      - "geodatosbolivia_mhe_geoportal_geonode_cobertuta_comuni_2012"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_cobertuta_comuni_2012/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1310784
      sha256: "04f0bb5e27cbf217bf449c346ec04e1c9c4f8b93c45aeda1e1eb9f3199aee25c"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_cobertuta_comuni_2012/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9461114
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_cobertuta_comuni_2012/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 683386
      sha256: "912f9174e0a726a9a7a9d3144ad1156b384a4fc6b6d83c665ca026f76daa018b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_cobertuta_comuni_2012/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_cobertuta_comuni_2012/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_cobertuta_comuni_2012/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.555676, -22.851619, -57.601473, -9.834184]
---

# Cobertuta_Comuni_2012

Capa vectorial geonode:Cobertuta_Comuni_2012 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Cobertuta_Comuni_2012`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_cobertuta_comuni_2012`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_cobertuta_comuni_2012)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 19279
- **Extensión WGS84:** `[-69.555676, -22.851619, -57.601473, -9.834184]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_cobertuta_comuni_2012/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_cobertuta_comuni_2012) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_cobertuta_comuni_2012`).
[^metadata]: Metadatos de geonode:Cobertuta_Comuni_2012 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_cobertuta_comuni_2012/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_cobertuta_comuni_2012/datapackage.json`).
