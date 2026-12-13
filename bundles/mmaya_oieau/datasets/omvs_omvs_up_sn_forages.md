---
type: "Dataset"
title: "OMVS_UP_SN_forages"
description: "Capa vectorial omvs:OMVS_UP_SN_forages de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_up_sn_forages"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_omvs_up_sn_forages)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_sn_forages/metadata.json"
    title: "Metadatos de omvs:OMVS_UP_SN_forages en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_sn_forages/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OMVS_UP_SN_forages"
    alt_label:
      - "omvs:OMVS_UP_SN_forages"
      - "geodatosbolivia_mmaya_oieau_omvs_omvs_up_sn_forages"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_up_sn_forages/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 34089
      sha256: "03e3ba40ac81a097581f3e65f227f6b1df583ee019e2c348daa928e8a2507160"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_up_sn_forages/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 159922
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_up_sn_forages/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 45065
      sha256: "22f43b506d7ab4c0ac94a9dda33d0b48feaf57f94dd2fffb685e1870631e4e39"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_sn_forages/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_sn_forages/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_sn_forages/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-16.422834, 12.438287, -11.374042, 16.626747]
---

# OMVS_UP_SN_forages

Capa vectorial omvs:OMVS_UP_SN_forages de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `omvs:OMVS_UP_SN_forages`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_omvs_omvs_up_sn_forages`](https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_up_sn_forages)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 425
- **Extensión WGS84:** `[-16.422834, 12.438287, -11.374042, 16.626747]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_sn_forages/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_omvs_up_sn_forages) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_up_sn_forages`).
[^metadata]: Metadatos de omvs:OMVS_UP_SN_forages en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_sn_forages/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_sn_forages/datapackage.json`).
