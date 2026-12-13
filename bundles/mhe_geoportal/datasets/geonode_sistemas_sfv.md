---
type: "Dataset"
title: "Sistemas_SFV"
description: "Capa vectorial geonode:Sistemas_SFV de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_sistemas_sfv"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_sistemas_sfv)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistemas_sfv/metadata.json"
    title: "Metadatos de geonode:Sistemas_SFV en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistemas_sfv/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Sistemas_SFV"
    alt_label:
      - "geonode:Sistemas_SFV"
      - "geodatosbolivia_mhe_geoportal_geonode_sistemas_sfv"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_sistemas_sfv/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2984378
      sha256: "f9657d2cb0602f0b383f9744ba5b24c8b00842d29da11aef875a6feb113ae9b2"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_sistemas_sfv/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 30308349
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_sistemas_sfv/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1988657
      sha256: "76389627d7cb88deb72c5f22d5f20ca3edde5d43cb581362ad7ad0ea18dc0c69"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistemas_sfv/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistemas_sfv/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistemas_sfv/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.5422, -22.8895, -57.5068, -9.7161]
---

# Sistemas_SFV

Capa vectorial geonode:Sistemas_SFV de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Sistemas_SFV`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_sistemas_sfv`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_sistemas_sfv)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 114478
- **Extensión WGS84:** `[-69.5422, -22.8895, -57.5068, -9.7161]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistemas_sfv/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_sistemas_sfv) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_sistemas_sfv`).
[^metadata]: Metadatos de geonode:Sistemas_SFV en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistemas_sfv/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistemas_sfv/datapackage.json`).
