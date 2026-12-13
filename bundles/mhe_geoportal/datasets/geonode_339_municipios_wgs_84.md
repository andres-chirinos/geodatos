---
type: "Dataset"
title: "_339_Municipios_WGS_84"
description: "Capa vectorial geonode:_339_Municipios_WGS_84 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_339_municipios_wgs_84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_339_municipios_wgs_84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_339_municipios_wgs_84/metadata.json"
    title: "Metadatos de geonode:_339_Municipios_WGS_84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_339_municipios_wgs_84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "_339_Municipios_WGS_84"
    alt_label:
      - "geonode:_339_Municipios_WGS_84"
      - "geodatosbolivia_mhe_geoportal_geonode_339_municipios_wgs_84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_339_municipios_wgs_84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8090145
      sha256: "b53633493fbb316ea706fd80eed3d9afb602714b3f75e3dbb6b08a2675401d73"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_339_municipios_wgs_84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27143365
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_339_municipios_wgs_84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2002428
      sha256: "052f1661a44d3b9d87766b3f9390e12078c6599911dd2071b47b999ba1433552"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_339_municipios_wgs_84/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_339_municipios_wgs_84/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_339_municipios_wgs_84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644827, -22.906568, -57.454433, -9.669633]
---

# _339_Municipios_WGS_84

Capa vectorial geonode:_339_Municipios_WGS_84 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:_339_Municipios_WGS_84`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_339_municipios_wgs_84`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_339_municipios_wgs_84)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 344
- **Extensión WGS84:** `[-69.644827, -22.906568, -57.454433, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_339_municipios_wgs_84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_339_municipios_wgs_84) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_339_municipios_wgs_84`).
[^metadata]: Metadatos de geonode:_339_Municipios_WGS_84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_339_municipios_wgs_84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_339_municipios_wgs_84/datapackage.json`).
