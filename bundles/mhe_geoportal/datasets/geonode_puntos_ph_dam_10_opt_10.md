---
type: "Dataset"
title: "Puntos_PH_DAM_10_opt_10"
description: "Capa vectorial geonode:Puntos_PH_DAM_10_opt_10 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_puntos_ph_dam_10_opt_10"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_puntos_ph_dam_10_opt_10)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_puntos_ph_dam_10_opt_10/metadata.json"
    title: "Metadatos de geonode:Puntos_PH_DAM_10_opt_10 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_puntos_ph_dam_10_opt_10/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Puntos_PH_DAM_10_opt_10"
    alt_label:
      - "geonode:Puntos_PH_DAM_10_opt_10"
      - "geodatosbolivia_mhe_geoportal_geonode_puntos_ph_dam_10_opt_10"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_puntos_ph_dam_10_opt_10/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4587
      sha256: "bcdbc6951f0d900f962e45408151348cc561b926a7ae205fabfc99ae56e6698f"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_puntos_ph_dam_10_opt_10/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1877
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_puntos_ph_dam_10_opt_10/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18472
      sha256: "570beceb1b4dfd992a2b5e65f38fa472378a46f484f6140a341d6a719bd35726"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_puntos_ph_dam_10_opt_10/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_puntos_ph_dam_10_opt_10/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_puntos_ph_dam_10_opt_10/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.050806, -20.920236, -64.138476, -15.384919]
---

# Puntos_PH_DAM_10_opt_10

Capa vectorial geonode:Puntos_PH_DAM_10_opt_10 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Puntos_PH_DAM_10_opt_10`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_puntos_ph_dam_10_opt_10`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_puntos_ph_dam_10_opt_10)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-68.050806, -20.920236, -64.138476, -15.384919]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_puntos_ph_dam_10_opt_10/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_puntos_ph_dam_10_opt_10) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_puntos_ph_dam_10_opt_10`).
[^metadata]: Metadatos de geonode:Puntos_PH_DAM_10_opt_10 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_puntos_ph_dam_10_opt_10/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_puntos_ph_dam_10_opt_10/datapackage.json`).
