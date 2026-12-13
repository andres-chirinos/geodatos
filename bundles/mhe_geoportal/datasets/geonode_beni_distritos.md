---
type: "Dataset"
title: "beni_distritos"
description: "Capa vectorial geonode:beni_distritos de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_beni_distritos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_beni_distritos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_beni_distritos/metadata.json"
    title: "Metadatos de geonode:beni_distritos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_beni_distritos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "beni_distritos"
    alt_label:
      - "geonode:beni_distritos"
      - "geodatosbolivia_mhe_geoportal_geonode_beni_distritos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_beni_distritos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8712
      sha256: "55d9598ad5561438263d20bbf75ebe27209b26addc56fd2c972711a6c65b1e40"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_beni_distritos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 18585
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_beni_distritos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24925
      sha256: "73fef71eb946c2158b3cb720c22f99e3b9dfaeec71f2fbb0ec87e02e8dfbaa0a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_beni_distritos/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_beni_distritos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_beni_distritos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.012594, -14.962654, -64.389655, -14.747795]
---

# beni_distritos

Capa vectorial geonode:beni_distritos de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:beni_distritos`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_beni_distritos`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_beni_distritos)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 12
- **Extensión WGS84:** `[-65.012594, -14.962654, -64.389655, -14.747795]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_beni_distritos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_beni_distritos) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_beni_distritos`).
[^metadata]: Metadatos de geonode:beni_distritos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_beni_distritos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_beni_distritos/datapackage.json`).
