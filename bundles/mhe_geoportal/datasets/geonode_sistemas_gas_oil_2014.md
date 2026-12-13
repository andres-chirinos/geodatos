---
type: "Dataset"
title: "Sistemas_gas_oil_2014"
description: "Capa vectorial geonode:Sistemas_gas_oil_2014 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_sistemas_gas_oil_2014"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_sistemas_gas_oil_2014)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistemas_gas_oil_2014/metadata.json"
    title: "Metadatos de geonode:Sistemas_gas_oil_2014 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistemas_gas_oil_2014/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Sistemas_gas_oil_2014"
    alt_label:
      - "geonode:Sistemas_gas_oil_2014"
      - "geodatosbolivia_mhe_geoportal_geonode_sistemas_gas_oil_2014"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_sistemas_gas_oil_2014/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3376
      sha256: "555e00684f380745ab8b80f680c2acc426b854e418c13e40b16fc715b224be8c"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_sistemas_gas_oil_2014/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4271
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_sistemas_gas_oil_2014/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20926
      sha256: "a9162d1da48425b8390c31bc8be6e7e667f982d2d6be191d440a6473f82e051c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistemas_gas_oil_2014/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistemas_gas_oil_2014/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistemas_gas_oil_2014/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.762551, -16.613213, -60.967183, -10.537381]
---

# Sistemas_gas_oil_2014

Capa vectorial geonode:Sistemas_gas_oil_2014 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Sistemas_gas_oil_2014`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_sistemas_gas_oil_2014`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_sistemas_gas_oil_2014)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-68.762551, -16.613213, -60.967183, -10.537381]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistemas_gas_oil_2014/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_sistemas_gas_oil_2014) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_sistemas_gas_oil_2014`).
[^metadata]: Metadatos de geonode:Sistemas_gas_oil_2014 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistemas_gas_oil_2014/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistemas_gas_oil_2014/datapackage.json`).
