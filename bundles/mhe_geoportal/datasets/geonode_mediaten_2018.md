---
type: "Dataset"
title: "MediaTen_2018"
description: "Capa vectorial geonode:MediaTen_2018 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_mediaten_2018"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_mediaten_2018)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mediaten_2018/metadata.json"
    title: "Metadatos de geonode:MediaTen_2018 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mediaten_2018/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "MediaTen_2018"
    alt_label:
      - "geonode:MediaTen_2018"
      - "geodatosbolivia_mhe_geoportal_geonode_mediaten_2018"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_mediaten_2018/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15913815
      sha256: "d1601677c0621e70053cad77188d35e7c96a3a00b4a39e1be2fff11fcbc9dc0c"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_mediaten_2018/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 44934655
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_mediaten_2018/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3582789
      sha256: "d3b68dca6e125eb056cfa33a086de055233c2c04863207f84fcf8642c9832014"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mediaten_2018/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mediaten_2018/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mediaten_2018/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.593128, -22.864116, -57.700456, -10.522061]
---

# MediaTen_2018

Capa vectorial geonode:MediaTen_2018 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:MediaTen_2018`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_mediaten_2018`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_mediaten_2018)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 17953
- **Extensión WGS84:** `[-69.593128, -22.864116, -57.700456, -10.522061]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mediaten_2018/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_mediaten_2018) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_mediaten_2018`).
[^metadata]: Metadatos de geonode:MediaTen_2018 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mediaten_2018/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mediaten_2018/datapackage.json`).
