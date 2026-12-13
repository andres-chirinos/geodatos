---
type: "Dataset"
title: "Cober_Elec_2016_Munipal"
description: "Capa vectorial geonode:Cober_Elec_2016_Munipal de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_cober_elec_2016_munipal"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_cober_elec_2016_munipal)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_cober_elec_2016_munipal/metadata.json"
    title: "Metadatos de geonode:Cober_Elec_2016_Munipal en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_cober_elec_2016_munipal/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cober_Elec_2016_Munipal"
    alt_label:
      - "geonode:Cober_Elec_2016_Munipal"
      - "geodatosbolivia_mhe_geoportal_geonode_cober_elec_2016_munipal"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_cober_elec_2016_munipal/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7729400
      sha256: "7fb06ca8d96c5f992b4c5f4dad1723ca1942ae7ba3ea78b92aa485dba9cbad5a"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_cober_elec_2016_munipal/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24879553
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_cober_elec_2016_munipal/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1964196
      sha256: "0401f721833dfd36b91acc1e56998fb974290a3a189fa07c59546d034ba2e500"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_cober_elec_2016_munipal/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_cober_elec_2016_munipal/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_cober_elec_2016_munipal/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644827, -22.906568, -57.454433, -9.669633]
---

# Cober_Elec_2016_Munipal

Capa vectorial geonode:Cober_Elec_2016_Munipal de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Cober_Elec_2016_Munipal`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_cober_elec_2016_munipal`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_cober_elec_2016_munipal)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 484
- **Extensión WGS84:** `[-69.644827, -22.906568, -57.454433, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_cober_elec_2016_munipal/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_cober_elec_2016_munipal) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_cober_elec_2016_munipal`).
[^metadata]: Metadatos de geonode:Cober_Elec_2016_Munipal en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_cober_elec_2016_munipal/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_cober_elec_2016_munipal/datapackage.json`).
