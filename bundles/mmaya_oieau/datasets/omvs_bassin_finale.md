---
type: "Dataset"
title: "OMVS_SW_BV_Senegal"
description: "Capa vectorial omvs:Bassin_finale de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_bassin_finale"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_bassin_finale)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_bassin_finale/metadata.json"
    title: "Metadatos de omvs:Bassin_finale en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_bassin_finale/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OMVS_SW_BV_Senegal"
    alt_label:
      - "omvs:Bassin_finale"
      - "geodatosbolivia_mmaya_oieau_omvs_bassin_finale"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_bassin_finale/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 20300
      sha256: "08b470422f48c3805b53151fa214ad82921910fc846f741fe39432d1062680ba"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_bassin_finale/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 34892
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_bassin_finale/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25600
      sha256: "a587f0198ed834f720bc8f6ddf41d1b8e4c2e37b78c5350d2bfc55d43f5fc89f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_bassin_finale/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_bassin_finale/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_bassin_finale/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-16.536785, 10.35529, -6.749228, 18.161798]
---

# OMVS_SW_BV_Senegal

Capa vectorial omvs:Bassin_finale de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `omvs:Bassin_finale`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_omvs_bassin_finale`](https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_bassin_finale)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-16.536785, 10.35529, -6.749228, 18.161798]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_bassin_finale/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_bassin_finale) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_bassin_finale`).
[^metadata]: Metadatos de omvs:Bassin_finale en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_bassin_finale/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_bassin_finale/datapackage.json`).
