---
type: "Dataset"
title: "BELGICA_URUBO"
description: "Capa vectorial geonode:BELGICA_URUBO de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_belgica_urubo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_belgica_urubo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_belgica_urubo/metadata.json"
    title: "Metadatos de geonode:BELGICA_URUBO en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_belgica_urubo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "BELGICA_URUBO"
    alt_label:
      - "geonode:BELGICA_URUBO"
      - "geodatosbolivia_mhe_geoportal_geonode_belgica_urubo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_belgica_urubo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7004
      sha256: "3c7791d9fb0b104788bde831a503f27f24b08ec08f92811b2add5af5d7a05df5"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_belgica_urubo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 19331
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_belgica_urubo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27283
      sha256: "187ab8070845163c25042a22527c7bc86ae326b60fdb9af5a83ca7bd28a20ab5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_belgica_urubo/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_belgica_urubo/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_belgica_urubo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.282368, -17.745147, -63.234016, -17.575773]
---

# BELGICA_URUBO

Capa vectorial geonode:BELGICA_URUBO de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:BELGICA_URUBO`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_belgica_urubo`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_belgica_urubo)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 57
- **Extensión WGS84:** `[-63.282368, -17.745147, -63.234016, -17.575773]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_belgica_urubo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_belgica_urubo) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_belgica_urubo`).
[^metadata]: Metadatos de geonode:BELGICA_URUBO en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_belgica_urubo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_belgica_urubo/datapackage.json`).
