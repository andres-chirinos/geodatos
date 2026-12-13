---
type: "Dataset"
title: "LMT_SistemaVillazon_20190"
description: "Capa vectorial geonode:LMT_SistemaVillazon_20190 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_lmt_sistemavillazon_20190"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_lmt_sistemavillazon_20190)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmt_sistemavillazon_20190/metadata.json"
    title: "Metadatos de geonode:LMT_SistemaVillazon_20190 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmt_sistemavillazon_20190/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "LMT_SistemaVillazon_20190"
    alt_label:
      - "geonode:LMT_SistemaVillazon_20190"
      - "geodatosbolivia_mhe_geoportal_geonode_lmt_sistemavillazon_20190"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_lmt_sistemavillazon_20190/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 51350
      sha256: "42b07368cb5c07afb0bee986e59bd65094fbad772c31310b233484ee9cf46d42"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_lmt_sistemavillazon_20190/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 172791
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_lmt_sistemavillazon_20190/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 53461
      sha256: "995db5f2d60ae1fced972c1ed4e99c4369ddb5396b119aca27cae2fbeb248936"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmt_sistemavillazon_20190/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmt_sistemavillazon_20190/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmt_sistemavillazon_20190/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.021646, -22.102747, -65.22179, -21.539948]
---

# LMT_SistemaVillazon_20190

Capa vectorial geonode:LMT_SistemaVillazon_20190 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:LMT_SistemaVillazon_20190`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_lmt_sistemavillazon_20190`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_lmt_sistemavillazon_20190)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 350
- **Extensión WGS84:** `[-66.021646, -22.102747, -65.22179, -21.539948]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmt_sistemavillazon_20190/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_lmt_sistemavillazon_20190) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_lmt_sistemavillazon_20190`).
[^metadata]: Metadatos de geonode:LMT_SistemaVillazon_20190 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmt_sistemavillazon_20190/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmt_sistemavillazon_20190/datapackage.json`).
