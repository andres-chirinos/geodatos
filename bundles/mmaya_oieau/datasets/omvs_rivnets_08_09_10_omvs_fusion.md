---
type: "Dataset"
title: "OMVS_SW_Rivnets OMM"
description: "Capa vectorial omvs:Rivnets_08_09_10_OMVS_fusion de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_oieau"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_rivnets_08_09_10_omvs_fusion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_rivnets_08_09_10_omvs_fusion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_rivnets_08_09_10_omvs_fusion/metadata.json"
    title: "Metadatos de omvs:Rivnets_08_09_10_OMVS_fusion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_rivnets_08_09_10_omvs_fusion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OMVS_SW_Rivnets OMM"
    alt_label:
      - "omvs:Rivnets_08_09_10_OMVS_fusion"
      - "geodatosbolivia_mmaya_oieau_omvs_rivnets_08_09_10_omvs_fusion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_rivnets_08_09_10_omvs_fusion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 48066
      sha256: "ae7f2fc6e6b3bff64b083c865dcd819abb03216fe72fea2e0801b699fe4dea63"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_rivnets_08_09_10_omvs_fusion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 300460
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_rivnets_08_09_10_omvs_fusion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 57247
      sha256: "7cb8b625ccba1f18149b22d004f0196685cf20a05cf2f70de3b380a6d1d1668b"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_oieau.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_rivnets_08_09_10_omvs_fusion/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_rivnets_08_09_10_omvs_fusion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_rivnets_08_09_10_omvs_fusion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-16.477083, 10.547917, -6.602083, 17.760417]
---

# OMVS_SW_Rivnets OMM

Capa vectorial omvs:Rivnets_08_09_10_OMVS_fusion de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `omvs:Rivnets_08_09_10_OMVS_fusion`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_omvs_rivnets_08_09_10_omvs_fusion`](https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_rivnets_08_09_10_omvs_fusion)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-16.477083, 10.547917, -6.602083, 17.760417]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_rivnets_08_09_10_omvs_fusion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_rivnets_08_09_10_omvs_fusion) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_rivnets_08_09_10_omvs_fusion`).
[^metadata]: Metadatos de omvs:Rivnets_08_09_10_OMVS_fusion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_rivnets_08_09_10_omvs_fusion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_rivnets_08_09_10_omvs_fusion/datapackage.json`).
