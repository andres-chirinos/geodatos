---
type: "Dataset"
title: "Poten_hidrico"
description: "Capa vectorial geonode:Poten_hidrico de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_poten_hidrico"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_poten_hidrico)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_poten_hidrico/metadata.json"
    title: "Metadatos de geonode:Poten_hidrico en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_poten_hidrico/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Poten_hidrico"
    alt_label:
      - "geonode:Poten_hidrico"
      - "geodatosbolivia_mhe_geoportal_geonode_poten_hidrico"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_poten_hidrico/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 54236
      sha256: "8355a09146cbec88e0bed83a71da532ab4be2ecadf33155954e4b8b2b8f321a3"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_poten_hidrico/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 113949
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_poten_hidrico/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 51658
      sha256: "878803bba052fc6106938566a69dfc6db3de2db89d0ebeb3f0e5ee5f4093dafd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_poten_hidrico/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_poten_hidrico/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_poten_hidrico/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.640762, -22.896133, -57.458096, -9.680567]
---

# Poten_hidrico

Capa vectorial geonode:Poten_hidrico de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Poten_hidrico`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_poten_hidrico`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_poten_hidrico)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-69.640762, -22.896133, -57.458096, -9.680567]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_poten_hidrico/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_poten_hidrico) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_poten_hidrico`).
[^metadata]: Metadatos de geonode:Poten_hidrico en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_poten_hidrico/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_poten_hidrico/datapackage.json`).
